#!/usr/bin/env python3
"""Builds the AllBagsNorth static site into ./site from the page content below.
Edit content here (or products in site/assets/products.js), then run: python3 _src/build.py"""
import pathlib, datetime

SITE = "https://allbagsnorth.com"
OUT = pathlib.Path(__file__).resolve().parent.parent  # repo root = web root
EMAIL = "support@allbagsnorth.com"

NAV = [("/", "Home"), ("/shop", "Shop"), ("/about", "About"), ("/order", "Contact")]
NAV_CTA = ("/shop", "Shop bags")

def page(slug, path, title, desc, body, extra_head=""):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/bag-white-team-logo.webp">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,600..900&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/style.css">
{extra_head}
</head>
<body>
<div class="banner">Team orders open for the season. <a href="/order">Ask about team pricing</a></div>
<header class="site"><div class="wrap">
  <a class="logo" href="/">ALLBAGS<span>NORTH</span></a>
  <nav class="main" aria-label="Main">{nav}<a class="cta" href="{NAV_CTA[0]}">{NAV_CTA[1]}</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div><a class="logo" href="/">ALLBAGS<span>NORTH</span></a>
      <p style="margin-top:10px">Custom hockey bags built for organization, team branding and security, with a hidden AirTag pocket in every bag.</p></div>
    <div><strong>Shop</strong><br><a href="/shop">All bags</a><br><a href="/order">Team orders</a><br><a href="/about">About us</a></div>
    <div><strong>Contact</strong><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="/order">Ask a question</a></div>
  </div>
  <div class="legal">&copy; <span data-year>{datetime.date.today().year}</span> AllBagsNorth &middot; <a href="/terms">Terms &amp; conditions</a> &middot; <a href="/privacy">Privacy policy</a></div>
</div></footer>
<script src="/assets/products.js"></script>
<script src="/assets/site.js"></script>
</body>
</html>
"""
    (OUT / f"{slug}.html").write_text(html)

NEWSLETTER = f"""
<section><div class="wrap"><div class="newsletter">
  <div><h2 style="margin:0">Get deals &amp; new bag drops</h2><p class="muted" style="color:#b9c9db;margin:6px 0 0">Occasional emails only. Unsubscribe anytime.</p></div>
  <form action="/send.php" method="post">
    <input type="hidden" name="form" value="newsletter">
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label class="hp" for="nl-email">Email</label>
    <input id="nl-email" type="email" name="email" placeholder="you@email.com" required aria-label="Email address">
    <button class="btn" type="submit">Sign up</button>
  </form>
</div></div></section>"""

REVIEW = """
<section class="dark"><div class="wrap review">
  <div class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
  <blockquote>&ldquo;My hockey bag from allbagsnorth keeps everything perfectly organized.&rdquo;</blockquote>
  <p class="muted">Jake M., AllBagsNorth customer</p>
</div></section>"""

ORG_LD = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"AllBagsNorth","url":"{SITE}","email":"{EMAIL}","description":"Custom hockey bags with team logos, organized compartments and a hidden AirTag pocket."}}</script>"""

page("index", "/", "Custom Hockey Bags with Logo & AirTag Pocket | AllBagsNorth",
     "Custom hockey bags with your team logo, name and number, organized gear compartments and a hidden AirTag pocket. Player bags and team orders.",
f"""
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow">AirTag pocket in every bag</span>
    <h1>Custom hockey bags that never go missing.</h1>
    <p class="lead">Your logo, your name, your colors. Organized compartments for every piece of gear, plus a hidden AirTag pocket so you always know where your bag is.</p>
    <div class="ctas"><a class="btn" href="/shop">Shop bags</a><a class="btn ghost" href="/order">Team orders</a></div>
    <div class="proof"><span>Your logo &amp; number</span><span>Hidden AirTag pocket</span><span>Team pricing</span></div>
  </div>
  <img class="hero-img" src="/assets/img/bag-white-team-logo.webp" alt="White custom hockey bag with an embroidered Shakopee Prior Lake team logo and black trim" width="1600" height="1200" fetchpriority="high">
</div></section>

<section><div class="wrap">
  <div class="section-head"><h2>Built for the rink.<br>Made for your team.</h2>
  <p class="muted">Every AllBagsNorth bag is customized for the player or team that carries it.</p></div>
  <div class="grid3">
    <div class="feature"><span class="num" aria-hidden="true">01</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 15.4 6.8 18.1l1-5.8L3.5 8.2l5.9-.9z"/></svg><h3>Personalized branding</h3><p>Team logo, player name, number and colors, so every bag looks like it belongs to your team.</p></div>
    <div class="feature"><span class="num" aria-hidden="true">02</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg><h3>Hidden AirTag pocket</h3><p>A secure, hidden pocket sized for an Apple AirTag lets you track your bag at rinks, hotels and airports.</p></div>
    <div class="feature"><span class="num" aria-hidden="true">03</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 11h18M10 4v16"/></svg><h3>Organized compartments</h3><p>Separate spaces for skates, helmet and wet gear keep clean and sweaty gear apart.</p></div>
  </div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="section-head"><h2>Made for real teams</h2><p class="muted">Every bag is built in your team's colors with your logo embroidered on the side.</p></div>
  <div class="gallery">
    <figure><img src="/assets/img/bag-navy-team.webp" alt="Navy custom hockey bag with yellow and white straps and an embroidered Lakers Hockey logo" width="1280" height="960" loading="lazy"><figcaption>Lakers Hockey &middot; navy, gold &amp; white</figcaption></figure>
    <figure><img src="/assets/img/bag-green-team.webp" alt="Green custom hockey bag with gold and white straps and an embroidered Edina Hockey shield logo" width="1600" height="1200" loading="lazy"><figcaption>Edina Hockey &middot; green, gold &amp; white</figcaption></figure>
    <figure><img src="/assets/img/bag-white-team-logo.webp" alt="White custom hockey bag with black zippers and an embroidered Shakopee Prior Lake logo" width="1600" height="1200" loading="lazy"><figcaption>Shakopee Prior Lake &middot; white &amp; black</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap grid2">
  <img class="photo" src="/assets/img/bag-interior-dividers.webp" alt="Inside an open hockey bag showing padded dividers that create separate gear compartments" width="1280" height="960" loading="lazy">
  <div>
    <h2>A place for everything</h2>
    <p class="muted">Padded dividers split the main compartment so skates, helmet and gloves each have their own space, and wet gear stays away from clean clothes. End pockets hold tape, a water bottle and your AirTag.</p>
    <p><a class="btn" href="/shop">Shop bags</a></p>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="section-head"><h2>Popular bags</h2><a class="btn ghost" href="/shop">See all bags &rarr;</a></div>
  <div class="products" data-products></div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><h2>How it works</h2></div>
  <ol class="steps">
    <li><strong>Pick your bag</strong><br><span class="muted">A single player bag or a team order.</span></li>
    <li><strong>Order online</strong><br><span class="muted">Secure checkout in a couple of minutes.</span></li>
    <li><strong>Send your design</strong><br><span class="muted">Email your logo, name, number and colors.</span></li>
    <li><strong>Hit the ice</strong><br><span class="muted">Your custom bag ships to your door.</span></li>
  </ol>
</div></section>
{REVIEW}
{NEWSLETTER}
""", ORG_LD)

page("shop", "/shop", "Shop Custom Hockey Bags | AllBagsNorth",
     "Shop custom hockey bags for players and teams. Add your logo, name and number. Every bag has organized compartments and a hidden AirTag pocket.",
f"""
<div class="pagehead"><div class="wrap"><h1>Shop custom hockey bags</h1>
<p class="muted">Every bag includes custom branding, organized compartments and a hidden AirTag pocket.</p></div></div>
<section><div class="wrap">
  <div class="products" data-products></div>
  <div class="notice" style="margin-top:32px"><strong>After you order:</strong> email your logo (PNG, PDF or SVG), name, number and colors to <a href="mailto:{EMAIL}">{EMAIL}</a>, or include them in the order form. We'll confirm your design before production.</div>
</div></section>
{REVIEW}
""")

page("about", "/about", "About AllBagsNorth | Custom Hockey Bags",
     "AllBagsNorth makes custom hockey bags for players and teams that care about organization, team branding and keeping their gear secure.",
f"""
<div class="pagehead"><div class="wrap"><h1>About AllBagsNorth</h1></div></div>
<section><div class="wrap grid2">
  <div class="prose">
    <h2 style="margin-top:0">Our story</h2>
    <p>AllBagsNorth makes custom sports bags for hockey players who care about staying organized and keeping their gear secure. We started with a simple idea: your bag should look like your team and should never go missing.</p>
    <h2>What we do</h2>
    <p><strong>Personalized bags:</strong> logos, colors and names for players and teams.</p>
    <p><strong>Smart security:</strong> a built-in, hidden AirTag pocket in every bag.</p>
    <p><strong>Organized storage:</strong> multiple compartments so skates, helmet and wet gear each have a place.</p>
    <p><a class="btn" href="/shop">Shop bags</a></p>
  </div>
  <img class="photo" src="/assets/img/bag-interior-green.webp" alt="Inside a green AllBagsNorth hockey bag showing the divided main compartment" width="1600" height="1200" loading="lazy">
</div></section>
{NEWSLETTER}
""")

page("order", "/order", "Contact & Team Orders | AllBagsNorth",
     "Questions about a custom hockey bag or a team order? Tell us your team, quantity and colors and we'll reply within one business day.",
f"""
<div class="pagehead"><div class="wrap"><h1>Questions &amp; team orders</h1>
<p class="muted">Tell us what you need and we'll reply within 1 business day. You can also email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></div>
<section><div class="wrap" style="max-width:820px">
  <p class="notice" data-form-msg hidden></p>
  <div class="formcard"><form class="stack" action="/send.php" method="post">
    <input type="hidden" name="form" value="order">
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="row2">
      <div><label for="name">Your name</label><input id="name" name="name" required autocomplete="name"></div>
      <div><label for="email">Email</label><input id="email" type="email" name="email" required autocomplete="email"></div>
    </div>
    <div class="row2">
      <div><label for="item">Interested in</label>
        <select id="item" name="item"><option value="player-bag">Custom player bag</option><option value="team-order">Team order (10+ bags)</option><option value="other">Something else</option></select></div>
      <div><label for="quantity">How many bags?</label><input id="quantity" name="quantity" type="number" min="1" value="1"></div>
    </div>
    <div class="row2">
      <div><label for="team">Team name / name on bag</label><input id="team" name="team"></div>
      <div><label for="colors">Colors</label><input id="colors" name="colors" placeholder="e.g. navy and red"></div>
    </div>
    <div><label for="needed_by">Needed by (optional)</label><input id="needed_by" name="needed_by" type="date"></div>
    <div><label for="message">Anything else?</label><textarea id="message" name="message" placeholder="Logo details, sizes, questions..."></textarea></div>
    <button class="btn" type="submit">Send</button>
  </form></div>
</div></section>
""")

page("terms", "/terms", "Terms & Conditions | AllBagsNorth",
     "Terms and conditions for orders from AllBagsNorth.",
f"""
<div class="pagehead"><div class="wrap"><h1>Terms &amp; conditions</h1></div></div>
<section><div class="wrap prose">
  <h2>Orders</h2><p>Orders are confirmed once payment is received. Custom bags go into production after you approve your design.</p>
  <h2>Custom products</h2><p>Because each bag is personalized, custom orders cannot be cancelled or returned after the design has been approved, unless the bag arrives damaged or differs from the approved design.</p>
  <h2>Damaged or incorrect items</h2><p>If your bag arrives damaged or doesn't match your approved design, email <a href="mailto:{EMAIL}">{EMAIL}</a> within 14 days of delivery with photos and we'll make it right.</p>
  <h2>AirTag</h2><p>Bags include a pocket designed for an Apple AirTag. AirTags are sold separately. AirTag is a trademark of Apple Inc.; AllBagsNorth is not affiliated with Apple.</p>
  <h2>Contact</h2><p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
""")

page("privacy", "/privacy", "Privacy Policy | AllBagsNorth",
     "How AllBagsNorth collects and uses your information.",
f"""
<div class="pagehead"><div class="wrap"><h1>Privacy policy</h1></div></div>
<section><div class="wrap prose">
  <h2>What we collect</h2><p>When you contact us, order or join our email list, we collect the details you give us, such as your name, email address and order details. Payments are processed by our payment provider; we do not see or store your full card number.</p>
  <h2>How we use it</h2><p>We use your information to answer questions, make and ship your order, and, if you signed up, send occasional emails about new bags and deals. We do not sell your information.</p>
  <h2>Your choices</h2><p>You can unsubscribe from emails at any time, or ask us to see or delete your information by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>Updates</h2><p>We may update this policy; the latest version is always on this page.</p>
</div></section>
""")

page("404", "/404", "Page not found | AllBagsNorth", "Page not found.",
"""<div class="pagehead"><div class="wrap"><h1>Page not found</h1><p><a class="btn" href="/">Back to home</a></p></div></div>""")

# sitemap + robots
today = datetime.date.today().isoformat()
urls = ["/", "/shop", "/about", "/order", "/terms", "/privacy"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", sorted(p.name for p in OUT.glob("*.html")))
