/* WebMCP: read-only tools for in-browser AI agents (feature-detected; no effect in normal browsers).
   Runs before the rest of site.js so an error elsewhere can't stop registration. */
(function () {
  var mc = navigator.modelContext;
  if (!mc || !(mc.registerTool || mc.provideContext)) return;
  var origin = location.origin;
  var teams = function () {
    return (window.ABN_TEAMS || []).map(function (t) {
      return { id: t.id, team: t.team + " " + t.nick, page: origin + t.page, image: /^https?:/.test(t.image) ? t.image : origin + t.image,
        options: (t.options || []).map(function (o) { return { option: o.label, price_usd: o.price }; }),
        matching_skate_guards: t.guard_text };
    });
  };
  var asText = function (o) { return { content: [{ type: "text", text: JSON.stringify(o) }] }; };
  var ro = { readOnlyHint: true };
  var tools = [
    { name: "list_team_hockey_bags", description: "List AllBagsNorth team hockey bags with options (plain, iron-on or embroidered name/number) and USD prices.",
      inputSchema: { type: "object", properties: {} }, annotations: ro, execute: function () { return asText(teams()); } },
    { name: "get_skate_guards", description: "Custom skate guard prices and options (youth/adult, team name or player name/number).",
      inputSchema: { type: "object", properties: {} }, annotations: ro,
      execute: function () { var g = window.ABN_GUARDS || {}; return asText({ page: origin + "/skate-guards",
        price_with_bag_usd: g.addon && g.addon.price, price_alone_usd: g.solo && g.solo.price, sizes: ["Youth", "Adult"] }); } },
    { name: "get_store_info", description: "Ordering basics: lead time, team order terms, payment, returns and contact.",
      inputSchema: { type: "object", properties: {} }, annotations: ro,
      execute: function () { return asText({ lead_time: window.ABN_LEADTIME, made_to_order: true,
        team_orders: "10+ bags: 10% off, or 15% back to the association as a fundraiser; custom logos need a 10-bag minimum",
        payment: ["Credit card", "PayPal"], returns: "Personalized orders can't be returned once production starts unless damaged or not as ordered.",
        custom_bag_designer: origin + "/custom-team-hockey-bags", faq: origin + "/faq", contact: "support@allbagsnorth.com" }); } },
    { name: "open_product_page", description: "Open a product page so the shopper can pick options and check out. id: a team id from list_team_hockey_bags, 'custom' or 'skate-guards'.",
      inputSchema: { type: "object", properties: { id: { type: "string", description: "Team id, 'custom' or 'skate-guards'" } }, required: ["id"] },
      execute: function (input) {
        var id = String((input && input.id) || "").toLowerCase(), url = id === "skate-guards" ? "/skate-guards" : id === "custom" ? "/custom-team-hockey-bags" : null;
        (window.ABN_TEAMS || []).forEach(function (t) { if (t.id === id) url = t.page; });
        if (!url) return asText({ error: "Unknown id. Call list_team_hockey_bags for valid ids." });
        setTimeout(function () { location.href = url; }, 50);
        return asText({ opening: origin + url });
      } }
  ];
  try {
    if (mc.registerTool) tools.forEach(function (t) { try { mc.registerTool(t); } catch (e) {} });
    else mc.provideContext({ tools: tools });
  } catch (e) {}
})();

(function () {
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]; }); };
  var money = function (n) { return "$" + n.toFixed(2); };
  var API = "https://api-ecommerce.hostinger.com/v2";
  var G = window.ABN_GUARDS;
  // Returns a cleaned phone number, or "" after showing an error.
  var readPhone = function (root, msg) {
    var el = root.querySelector("[data-phone]"), v = (el.value || "").trim();
    if (v.replace(/\D/g, "").length < 10) { msg.hidden = false; msg.textContent = "Please enter a mobile phone number so we can text you about pickup or delivery."; el.focus(); return ""; }
    return v;
  };
  var newRef = function () { return "ABN-" + Date.now().toString(36).toUpperCase().slice(-6) + Math.random().toString(36).slice(2, 4).toUpperCase(); };
  // Save the personalization privately, then open the store checkout. Falls back to the order form.
  var checkout = function (items, pre, btn, msg, fallback, label) {
    try { var fd = new FormData(); fd.append("form", "presale"); for (var k in pre) fd.append(k, pre[k]); navigator.sendBeacon("/send.php", fd); } catch (err) {}
    try { window.ABN_STAT && window.ABN_STAT("checkout"); } catch (err) {}
    btn.disabled = true; btn.textContent = "Loading checkout…";
    fetch(API + "/channels/" + window.ABN_CHANNEL + "/checkout", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items: items, success_url: location.origin + "/thanks?ref=" + pre.ref, cancel_url: location.href.split("?")[0], locale: "en" })
    }).then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
      .then(function (d) { if (d && d.url) location.href = d.url; else throw 0; })
      .catch(function () {
        btn.disabled = false; btn.textContent = label;
        msg.hidden = false;
        msg.innerHTML = 'Online checkout is unavailable right now. <a href="' + esc(fallback) + '">Order through our form</a> and we\'ll send you a secure payment link.';
      });
  };
  var guardFields = function (pfx) {
    return '<div class="gopts"><div class="pz-row g2"><label>Size<select data-gsize><option>Youth</option><option>Adult</option></select></label>' +
      '<label>On the guards<select data-gtext><option value="team">Team name</option><option value="player">Name &amp; number</option></select></label></div>' +
      '<div class="pz-row gpz" hidden><label>Name on guards<input type="text" maxlength="12" autocomplete="off" data-gname placeholder="' + pfx + '"></label>' +
      '<label class="pz-num">Number<input type="text" inputmode="numeric" maxlength="2" autocomplete="off" data-gnum placeholder="17"></label></div></div>';
  };
  // Returns {size, text} or an error string.
  var readGuards = function (root, t, fbName, fbNum) {
    var size = root.querySelector("[data-gsize]").value, mode = root.querySelector("[data-gtext]").value;
    if (mode === "team") return { size: size, text: "TEAM NAME: " + t.guard_text };
    var n = (root.querySelector("[data-gname]").value || "").trim().toUpperCase() || fbName || "";
    var u = (root.querySelector("[data-gnum]").value || "").trim() || fbNum || "";
    if (!n && !u) return "Please enter the name and/or number for the skate guards.";
    if (u && !/^[0-9]{1,2}$/.test(u)) return "Numbers can be 0–99.";
    return { size: size, text: "PLAYER: " + (n + " " + u).trim() };
  };
  document.addEventListener("change", function (e) {
    if (e.target.matches("[data-gtext]")) e.target.closest(".gopts").querySelector(".gpz").hidden = e.target.value !== "player";
    if (e.target.matches("[data-g]")) e.target.closest(".gaddon").querySelector(".gopts").hidden = !e.target.checked;
  });

  // ---- Team bag cards (hockey-card style) ----
  var box = document.querySelector("[data-products]");
  if (box && window.ABN_TEAMS) {
    var limit = parseInt(box.getAttribute("data-limit") || "0", 10);
    var only = box.getAttribute("data-team");
    var teams = only ? window.ABN_TEAMS.filter(function (x) { return x.id === only; }) : (limit ? window.ABN_TEAMS.slice(0, limit) : window.ABN_TEAMS);
    box.innerHTML = teams.map(function (t) {
      var o0 = t.options[0];
      var opts = t.options.map(function (o, i) {
        return '<label class="opt"><input type="radio" name="opt-' + esc(t.id) + '" value="' + i + '"' + (i === 0 ? " checked" : "") + '>' +
          '<span>' + esc(o.label) + '</span><b>' + money(o.price) + '</b></label>';
      }).join("");
      return '<article class="hcard" style="--c1:' + esc(t.colors[0]) + ';--c2:' + esc(t.colors[1]) + '" data-team="' + esc(t.id) + '">' +
        '<div class="hcard-top"><span class="hcard-team">' + (t.page && !only ? '<a href="' + esc(t.page) + '">' + esc(t.team) + '</a>' : esc(t.team)) + '</span><span class="hcard-nick">' + esc(t.nick) + '</span></div>' +
        '<div class="hcard-photo"><img' + (t.fit ? ' style="object-fit:' + esc(t.fit) + '"' : '') + ' src="' + esc(t.image) + '"' + (t.image_srcset ? ' srcset="' + esc(t.image_srcset) + '" sizes="' + esc(window.ABN_IMG_SIZES || "100vw") + '"' : '') + ' alt="' + esc(t.alt) + '" loading="lazy"></div>' +
        '<div class="hcard-body">' +
          '<div class="hcard-price"><span data-price>' + money(o0.price) + '</span>' + (o0.was ? ' <s data-was>' + money(o0.was) + '</s>' : '') + (t.instock ? ' <span class="instock">In stock</span>' : '') + '</div>' +
          '<fieldset class="opts"><legend>Personalization</legend>' + opts + '</fieldset>' +
          '<div class="pz" hidden><div class="pz-row"><label>Name on bag<input type="text" maxlength="18" autocomplete="off" data-pname placeholder="e.g. SMITH"></label>' +
          '<label class="pz-num">Number<input type="text" inputmode="numeric" maxlength="2" pattern="[0-9]{1,2}" autocomplete="off" data-pnum placeholder="17"></label></div>' +
          '<p class="hint" style="margin:4px 0 0">Leave the number blank if you only want a name. Ordering several bags? Reply to your confirmation email with the other names and numbers.</p></div>' +
          (G ? '<div class="gaddon"><label class="gchk"><input type="checkbox" data-g> <span>Add matching skate guards</span><b>+' + money(G.addon.price) + '</b></label>' + guardFields("SMITH").replace('<div class="gopts">', '<div class="gopts" hidden>') + '</div>' : '') +
          '<p class="leadtime"' + (o0.instock ? ' hidden' : '') + '>&#9201; <span><b>Made to order.</b> Ships in about ' + (window.ABN_LEADTIME || "3–6 weeks") + '.</span></p>' +
          '<label class="phone">Mobile phone (for pickup/delivery texts)<input type="tel" inputmode="tel" autocomplete="tel" maxlength="20" data-phone placeholder="952-555-0123" required></label>' +
          '<div class="buyrow"><label class="qty">Qty <input type="number" min="1" max="50" value="1" data-qty></label>' +
          '<button class="btn" type="button" data-buy>Buy now</button></div>' +
          '<p class="hcard-note" data-msg hidden></p>' +
        '</div></article>';
    }).join("") + (only ? "" :
      '<a class="hcard hcard-custom" href="/custom-team-hockey-bags">' +
        '<div class="hcard-top"><span class="hcard-team">Custom / new team</span><span class="hcard-nick">Any team</span></div>' +
        '<div class="hcard-photo custom-art"><span>+</span><b>Your logo</b><small>Your colors</small></div>' +
        '<div class="hcard-body"><p style="margin:0">Don\'t see your team? Upload your logo, pick your team colors and we\'ll send a mockup and quote. 10-bag minimum.</p>' +
        '<span class="btn" style="margin-top:auto">Design your bag</span></div></a>');

    box.addEventListener("change", function (e) {
      if (e.target.type !== "radio" || !/^opt-/.test(e.target.name)) return;
      var card = e.target.closest(".hcard");
      var t = window.ABN_TEAMS.filter(function (x) { return x.id === card.getAttribute("data-team"); })[0];
      var o = t.options[+e.target.value];
      card.querySelector("[data-price]").textContent = money(o.price);
      var oo = t.options[+e.target.value]; card.querySelector(".pz").hidden = !/name/i.test(oo.label);
      card.querySelector(".leadtime").hidden = !!oo.instock;
      var was = card.querySelector("[data-was]"); if (was) was.textContent = o.was ? money(o.was) : "";
    });

    box.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-buy]"); if (!btn) return;
      var card = btn.closest(".hcard");
      var t = window.ABN_TEAMS.filter(function (x) { return x.id === card.getAttribute("data-team"); })[0];
      var sel = card.querySelector("input[type=radio]:checked");
      var o = t.options[sel ? +sel.value : 0];
      var qty = Math.max(1, Math.min(50, parseInt(card.querySelector("[data-qty]").value, 10) || 1));
      var msg = card.querySelector("[data-msg]");
      var optIdx = sel ? +sel.value : 0;
      var pname = (card.querySelector("[data-pname]").value || "").trim().toUpperCase();
      var pnum = (card.querySelector("[data-pnum]").value || "").trim();
      if (/name/i.test(o.label) && !pname && !pnum) {
        msg.hidden = false; msg.textContent = "Please enter the name and/or number for the bag.";
        card.querySelector("[data-pname]").focus(); return;
      }
      if (pnum && !/^[0-9]{1,2}$/.test(pnum)) { msg.hidden = false; msg.textContent = "Numbers can be 0–99."; return; }
      var phone = readPhone(card, msg); if (!phone) return;
      var gd = null, gbox = card.querySelector("[data-g]");
      if (G && gbox && gbox.checked) {
        gd = readGuards(card, t, pname, pnum);
        if (typeof gd === "string") { msg.hidden = false; msg.textContent = gd; return; }
      }
      msg.hidden = true;
      var ref = newRef();
      var items = [{ variant_id: o.variant, quantity: qty }];
      if (o.field) items[0].custom_field_values = [{ custom_field_id: o.field, value: ((pname + " " + pnum).trim() || "See order notes") + (qty > 1 ? " (other names: reply to confirmation email)" : "") + " | Phone: " + phone }];
      var pre = { ref: ref, team: t.team, option: o.label, variant: o.variant, quantity: String(qty), pname: pname, pnum: pnum, phone: phone };
      if (gd) {
        items.push({ variant_id: G.addon.sizes[gd.size], quantity: qty });
        pre.guards_variant = G.addon.sizes[gd.size]; pre.guards_size = gd.size; pre.guards_text = gd.text; pre.guards_qty = String(qty);
      }
      var fallback = "/order?item=" + encodeURIComponent(t.team + " — " + o.label + (pname || pnum ? " — " + pname + " " + pnum : "") + (gd ? " + skate guards (" + gd.size + ", " + gd.text + ")" : "")) + "&qty=" + qty + "&phone=" + encodeURIComponent(phone);
      checkout(items, pre, btn, msg, fallback, "Buy now");
    });
  }

  // ---- Skate guards (standalone) ----
  var gb = document.querySelector("[data-guards]");
  if (gb && G && window.ABN_TEAMS) {
    var T = window.ABN_TEAMS, firstImg = T.filter(function (x) { return x.guard_image; })[0];
    gb.innerHTML = '<article class="hcard gcard" style="--c1:' + esc(T[0].colors[0]) + ';--c2:' + esc(T[0].colors[1]) + '">' +
      '<div class="hcard-top"><span class="hcard-team">Skate guards</span><span class="hcard-nick" data-gnick>' + esc(T[0].guard_text) + '</span></div>' +
      '<div class="hcard-photo"><img data-gimg src="' + esc(T[0].guard_image || firstImg.guard_image) + '" alt="Custom team skate guards"></div>' +
      '<div class="hcard-body"><div class="hcard-price"><span>' + money(G.solo.price) + '</span> <small class="muted">per pair</small></div>' +
      '<label class="gteam">Team<select data-gteam>' + T.map(function (x, i) { return '<option value="' + i + '">' + esc(x.team + (x.nick && !/^(Hockey|SPL)$/.test(x.nick) ? " " + x.nick : "")) + '</option>'; }).join("") + '</select></label>' +
      '<p class="hint" data-gsample style="margin:-4px 0 0" hidden>Photo shows a sample design; yours will be in your team\'s colors.</p>' +
      guardFields("SMITH") +
      '<p class="leadtime">&#9201; <span><b>Made to order.</b> Ships in about ' + (window.ABN_LEADTIME || "3–6 weeks") + '.</span></p>' +
      '<label class="phone">Mobile phone (for pickup/delivery texts)<input type="tel" inputmode="tel" autocomplete="tel" maxlength="20" data-phone placeholder="952-555-0123" required></label>' +
      '<div class="buyrow"><label class="qty">Qty <input type="number" min="1" max="50" value="1" data-qty></label><button class="btn" type="button" data-gbuy>Buy now</button></div>' +
      '<p class="hcard-note" data-msg hidden></p></div></article>';
    var gc = gb.querySelector(".gcard");
    var gShow = function () {
      var t = T[+gb.querySelector("[data-gteam]").value];
      var player = gb.querySelector("[data-gtext]").value === "player";
      gc.style.setProperty("--c1", t.colors[0]); gc.style.setProperty("--c2", t.colors[1]);
      gb.querySelector("[data-gnick]").textContent = player ? "Name & number" : t.guard_text;
      var img = player ? t.guard_player_image : t.guard_image;
      gb.querySelector("[data-gimg]").src = img || (player ? T[0].guard_player_image : firstImg.guard_image);
      gb.querySelector("[data-gsample]").hidden = !!img;
    };
    gb.addEventListener("change", function (e) { if (e.target.matches("[data-gteam],[data-gtext]")) gShow(); });
    gb.querySelector("[data-gbuy]").addEventListener("click", function () {
      var t = T[+gb.querySelector("[data-gteam]").value], m = gb.querySelector("[data-msg]"), btn = this;
      var gd = readGuards(gb, t);
      if (typeof gd === "string") { m.hidden = false; m.textContent = gd; return; }
      var phone = readPhone(gb, m); if (!phone) return;
      m.hidden = true;
      var qty = Math.max(1, Math.min(50, parseInt(gb.querySelector("[data-qty]").value, 10) || 1));
      var v = G.solo.sizes[gd.size], ref = newRef();
      checkout([{ variant_id: v, quantity: qty }],
        { ref: ref, team: t.team, option: "Skate guards only", variant: "", quantity: "0", pname: "", pnum: "",
          guards_variant: v, guards_size: gd.size, guards_text: gd.text, guards_qty: String(qty), phone: phone },
        btn, m, "/order?item=" + encodeURIComponent("Skate guards — " + t.team + " — " + gd.size + " — " + gd.text) + "&qty=" + qty, "Buy now");
    });
  }

  // ---- Order form prefill ----
  var q = function (k) { var m = location.search.match(new RegExp("[?&]" + k + "=([^&]+)")); return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : null; };
  var item = document.querySelector("#item");
  if (item && q("item")) {
    var v = q("item"), found = false;
    for (var i = 0; i < item.options.length; i++) if (item.options[i].value === v) found = true;
    if (!found) { var op = document.createElement("option"); op.value = op.textContent = v; item.appendChild(op); }
    item.value = v;
  }
  var qty = document.querySelector("#quantity"); if (qty && q("qty")) qty.value = q("qty");
  var ph = document.querySelector("#phone"); if (ph && q("phone")) ph.value = q("phone");

  var msg = document.querySelector("[data-form-msg]");
  if (msg) {
    if (/[?&]sent=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Thanks! We got your message and will reply within 1 business day."; }
    if (/[?&]error=min/.test(location.search)) { msg.hidden = false; msg.textContent = "New team logos have a 10-bag minimum. For fewer bags, email support@allbagsnorth.com and we'll see what we can do."; }
    if (/[?&]error=file/.test(location.search)) { msg.hidden = false; msg.textContent = "That logo file couldn't be uploaded. Use a PNG, JPG, SVG, PDF, AI or EPS under 10 MB, or email it to support@allbagsnorth.com."; }
    if (/[?&]sent=1/.test(location.search) && document.getElementById("customForm")) { msg.textContent = "Thanks! We got your logo and colors and will send a mockup and quote within 1 business day."; }
    if (/[?&]error=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Sorry, something went wrong. Please email support@allbagsnorth.com."; }
  }
  // ---- Custom bag live preview ----
  var cf = document.getElementById("customForm"), pc = document.querySelector(".preview-card");
  if (cf && pc) {
    var hexOf = function (name) {
      var r = cf.querySelector('input[name="' + name + '"]:checked');
      if (!r) return "";
      if (r.hasAttribute("data-other")) { var p = cf.querySelector('[data-picker="' + name + '"]'); return p ? p.value : ""; }
      return r.getAttribute("data-hex") || "";
    };
    var pzSel = cf.querySelector("#personalization"), pzBox = cf.querySelector("[data-pz-fields]");
    var paint = function () {
      pc.style.setProperty("--b1", hexOf("color1") || "#111111");
      pc.style.setProperty("--b2", hexOf("color2") || "#ffffff");
      var on = pzSel && pzSel.value !== "None";
      if (pzBox) pzBox.hidden = !on;
      var nm = on ? (cf.querySelector("#bag_name").value || "").trim().toUpperCase() : "";
      var nu = on ? (cf.querySelector("#bag_number").value || "").replace(/[^0-9]/g, "").slice(0, 2) : "";
      pc.querySelector("[data-pv-name]").textContent = nm;
      pc.querySelectorAll("[data-pv-num]").forEach(function (el) { el.textContent = nu; });
    };
    cf.addEventListener("change", paint); cf.addEventListener("input", function (e) {
      if (e.target.matches("[data-picker]")) {
        var other = e.target.closest(".sw-other").querySelector("input[type=radio]"); other.checked = true;
      }
      paint();
    });
    var file = cf.querySelector("#logo"), img = pc.querySelector("[data-logo-img]"), hint = pc.querySelector("[data-logo-hint]"), ring = pc.querySelector("[data-logo-ring]");
    file.addEventListener("change", function () {
      var f = file.files && file.files[0];
      if (!f) { img.style.display = "none"; hint.style.display = ""; ring.style.display = ""; return; }
      if (f.size > 10 * 1024 * 1024) { alert("Please choose a logo under 10 MB."); file.value = ""; return; }
      if (/^image\//.test(f.type)) {
        var rd = new FileReader();
        rd.onload = function () { img.setAttribute("href", rd.result); img.style.display = ""; hint.style.display = "none"; ring.style.display = "none"; };
        rd.readAsDataURL(f);
      } else { img.style.display = "none"; hint.textContent = "Logo file attached ✓"; hint.style.display = ""; }
    });
    paint();
  }

  var refEl = document.querySelector("[data-ref]");
  if (refEl && q("ref")) {
    refEl.textContent = q("ref"); refEl.parentNode.hidden = false;
    try { var d = new FormData(); d.append("form", "presale_done"); d.append("ref", q("ref")); navigator.sendBeacon("/send.php", d); } catch (e) {}
  }



  // Home hero: thumbnails swap the main photo
  var hm = document.querySelector("[data-hero-main]");
  if (hm) document.querySelectorAll(".hero-thumbs button").forEach(function (b) {
    b.addEventListener("click", function () {
      hm.removeAttribute("srcset"); hm.src = b.getAttribute("data-src"); hm.alt = b.getAttribute("data-alt");
      document.querySelectorAll(".hero-thumbs button").forEach(function (x) { x.classList.toggle("on", x === b); });
    });
  });

  var y = document.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
})();

/* Private visit stats (stats.php): page views and "Buy now" clicks. No cookies.
   Visit any page with ?notrack=1 to stop counting your own visits on this browser (?notrack=0 to undo). */
(function () {
  var nt = /[?&]notrack=([01])/.exec(location.search);
  try { if (nt) { if (nt[1] === "1") localStorage.setItem("abn_notrack", "1"); else localStorage.removeItem("abn_notrack"); } } catch (e) {}
  var off = function () { try { return localStorage.getItem("abn_notrack") === "1"; } catch (e) { return false; } };
  var send = function (ev) {
    if (off() || !navigator.sendBeacon) return;
    try {
      var fd = new FormData(), ref = "";
      try { var r = document.referrer && new URL(document.referrer); if (r && r.host !== location.host) ref = r.host; } catch (e) {}
      var src = /[?&]utm_source=([^&#]+)/.exec(location.search);
      fd.append("e", ev); fd.append("p", location.pathname); fd.append("r", ref);
      fd.append("s", src ? decodeURIComponent(src[1]) : ""); fd.append("w", String(window.innerWidth || 0));
      navigator.sendBeacon("/stats.php", fd);
    } catch (e) {}
  };
  window.ABN_STAT = send;
  send("view");
})();
