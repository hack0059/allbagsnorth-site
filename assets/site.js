(function () {
  // Render products wherever a [data-products] container exists
  var box = document.querySelector("[data-products]");
  if (box && window.ABN_PRODUCTS) {
    var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); };
    box.innerHTML = window.ABN_PRODUCTS.map(function (p) {
      var img = p.image
        ? '<img class="ph" src="' + esc(p.image) + '" alt="' + esc(p.alt || p.name) + '" loading="lazy">'
        : '<div class="ph" role="img" aria-label="' + esc(p.alt || p.name) + '"></div>';
      var price = (typeof p.price === "number")
        ? '<div class="price">$' + p.price.toFixed(2).replace(/\.00$/, "") + (p.priceNote ? ' <small class="muted" style="font-size:.9rem;font-weight:600">' + esc(p.priceNote) + '</small>' : '') + '</div>'
        : '<div class="price muted" style="font-size:1.1rem">Price coming soon</div>';
      var btn = (p.buyUrl && typeof p.price === "number")
        ? '<a class="btn" href="' + esc(p.buyUrl) + '" rel="noopener">Buy now</a>'
        : '<a class="btn ghost" href="/order?item=' + encodeURIComponent(p.id) + '">Ask about this bag</a>';
      return '<article class="product">' + img + '<div class="body">' +
        (p.badge ? '<span class="badge">' + esc(p.badge) + '</span>' : '') +
        '<h3>' + esc(p.name) + '</h3>' + price +
        '<ul>' + p.bullets.map(function (b) { return '<li>' + esc(b) + '</li>'; }).join("") + '</ul>' +
        btn + '</div></article>';
    }).join("");
  }
  // Prefill order form item from ?item=
  var sel = document.querySelector("#item");
  if (sel) {
    var m = location.search.match(/[?&]item=([^&]+)/);
    if (m) sel.value = decodeURIComponent(m[1]);
  }
  // Form result messages (?sent=1 / ?error=1)
  var msg = document.querySelector("[data-form-msg]");
  if (msg) {
    if (/[?&]sent=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Thanks! We got your message and will reply within 1 business day."; }
    if (/[?&]error=1/.test(location.search)) { msg.hidden = false; msg.textContent = "Sorry, something went wrong. Please email support@allbagsnorth.com."; }
  }
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = new Date().getFullYear();
})();
