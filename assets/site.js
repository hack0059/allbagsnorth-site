(function () {
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]; }); };
  var money = function (n) { return "$" + n.toFixed(2); };
  var API = "https://api-ecommerce.hostinger.com/v2";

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
        '<div class="hcard-photo"><img' + (t.fit ? ' style="object-fit:' + esc(t.fit) + '"' : '') + ' src="' + esc(t.image) + '" alt="' + esc(t.alt) + '" loading="lazy"></div>' +
        '<div class="hcard-body">' +
          '<div class="hcard-price"><span data-price>' + money(o0.price) + '</span>' + (o0.was ? ' <s data-was>' + money(o0.was) + '</s>' : '') + '</div>' +
          '<fieldset class="opts"><legend>Personalization</legend>' + opts + '</fieldset>' +
          '<div class="buyrow"><label class="qty">Qty <input type="number" min="1" max="50" value="1" data-qty></label>' +
          '<button class="btn" type="button" data-buy>Buy now</button></div>' +
          '<p class="hcard-note" data-msg hidden></p>' +
        '</div></article>';
    }).join("");

    box.addEventListener("change", function (e) {
      if (e.target.type !== "radio") return;
      var card = e.target.closest(".hcard");
      var t = window.ABN_TEAMS.filter(function (x) { return x.id === card.getAttribute("data-team"); })[0];
      var o = t.options[+e.target.value];
      card.querySelector("[data-price]").textContent = money(o.price);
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
      var fallback = "/order?item=" + encodeURIComponent(t.team + " — " + o.label) + "&qty=" + qty;
      btn.disabled = true; btn.textContent = "Loading checkout…";
      fetch(API + "/channels/" + window.ABN_CHANNEL + "/checkout", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items: [{ variant_id: o.variant, quantity: qty }],
          success_url: location.origin + "/thanks", cancel_url: location.origin + "/shop", locale: "en" })
      }).then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
        .then(function (d) { if (d && d.url) location.href = d.url; else throw 0; })
        .catch(function () {
          btn.disabled = false; btn.textContent = "Buy now";
          msg.hidden = false;
          msg.innerHTML = 'Online checkout is unavailable right now. <a href="' + esc(fallback) + '">Order through our form</a> and we\'ll send you a secure payment link.';
        });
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

  var msg = document.querySelector("[data-form-msg]");
  if (msg) {
    if (/[?&]sent=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Thanks! We got your message and will reply within 1 business day."; }
    if (/[?&]error=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Sorry, something went wrong. Please email support@allbagsnorth.com."; }
  }
  var y = document.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
})();
