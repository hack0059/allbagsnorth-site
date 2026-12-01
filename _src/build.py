#!/usr/bin/env python3
"""Builds the AllBagsNorth static site (repo root = web root).
Edit page content below, products/prices in assets/products.js, then run: python3 _src/build.py"""
import pathlib, datetime, hashlib

SITE = "https://allbagsnorth.com"
OUT = pathlib.Path(__file__).resolve().parent.parent  # repo root = web root
EMAIL = "support@allbagsnorth.com"

def _v(rel):
    return hashlib.md5((OUT / rel).read_bytes()).hexdigest()[:8]

NAV = [("/", "Home"), ("/shop", "Shop"), ("/about", "About"), ("/order", "Team orders")]
NAV_CTA = ("/shop", "Shop bags")

PUCK = '<svg class="puck" viewBox="0 0 32 32" aria-hidden="true"><ellipse cx="16" cy="20" rx="14" ry="6" fill="#0b0d10"/><rect x="2" y="13" width="28" height="7" fill="#0b0d10"/><ellipse cx="16" cy="13" rx="14" ry="6" fill="#2a313b"/><ellipse cx="16" cy="13" rx="9" ry="3.6" fill="none" stroke="#b8442f" stroke-width="1.6"/></svg>'

RINK = '''<svg class="rink" viewBox="0 0 1200 640" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <g opacity=".07">
    <rect x="290" y="0" width="26" height="640" fill="#1c1d1f"/>
    <rect x="884" y="0" width="26" height="640" fill="#1c1d1f"/>
    <rect x="592" y="0" width="16" height="640" fill="#b8442f"/>
    <circle cx="600" cy="320" r="150" fill="none" stroke="#1c1d1f" stroke-width="6"/>
    <circle cx="600" cy="320" r="10" fill="#1c1d1f"/>
    <circle cx="1090" cy="130" r="110" fill="none" stroke="#b8442f" stroke-width="6"/>
    <circle cx="1090" cy="130" r="12" fill="#b8442f"/>
    <circle cx="1090" cy="510" r="110" fill="none" stroke="#b8442f" stroke-width="6"/>
    <circle cx="1090" cy="510" r="12" fill="#b8442f"/>
    <circle cx="120" cy="130" r="110" fill="none" stroke="#b8442f" stroke-width="6"/>
    <circle cx="120" cy="510" r="110" fill="none" stroke="#b8442f" stroke-width="6"/>
  </g>
</svg>'''

def page(slug, path, title, desc, body, extra_head=""):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/bag-white-team-logo.webp">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Barlow:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/style.css?v={_v('assets/style.css')}">
{extra_head}
</head>
<body>
<div class="banner">Team bags from $99.99 &middot; Name &amp; number options<span class="opt-m"> &middot; <a href="/order">Ask about team pricing</a></span></div>
<header class="site"><div class="wrap">
  <a class="logo" href="/">{PUCK}AllBags<span>North</span></a>
  <a class="btn mobile-bar" href="/shop">Shop</a>
  <nav class="main" aria-label="Main">{nav}<a class="cta" href="{NAV_CTA[0]}">{NAV_CTA[1]}</a></nav>
</div></header>
<main>
{body}
</main>
<div class="stripes" aria-hidden="true"></div>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div><a class="logo" href="/">{PUCK}AllBags<span>North</span></a>
      <p style="margin-top:12px">Custom team hockey bags with your logo, name and number, organized compartments and a hidden AirTag pocket.</p></div>
    <div><strong>Shop</strong><a href="/shop">Team bags</a><br><a href="/order">Team orders</a><br><a href="/about">About us</a></div>
    <div><strong>Contact</strong><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="/order">Ask a question</a></div>
  </div>
  <div class="legal">&copy; <span data-year>{datetime.date.today().year}</span> AllBagsNorth &middot; <a href="/terms">Terms &amp; conditions</a> &middot; <a href="/privacy">Privacy policy</a></div>
</div></footer>
<script src="/assets/products.js?v={_v('assets/products.js')}"></script>
<script src="/assets/site.js?v={_v('assets/site.js')}"></script>
</body>
</html>
"""
    (OUT / f"{slug}.html").write_text(html)

NEWSLETTER = """
<section><div class="wrap"><div class="newsletter">
  <div><h2 style="margin:0">Get deals &amp; new bag drops</h2><p class="muted" style="margin:8px 0 0">Season promos and new team bags. Occasional emails only.</p></div>
  <form action="/send.php" method="post">
    <input type="hidden" name="form" value="newsletter">
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="email" name="email" placeholder="you@email.com" required aria-label="Email address">
    <button class="btn" type="submit">Sign up</button>
  </form>
</div></div></section>"""

REVIEW = """
<section class="board"><div class="wrap review">
  <div class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
  <blockquote>&ldquo;My hockey bag from allbagsnorth keeps everything perfectly organized.&rdquo;</blockquote>
  <p class="muted">Jake M., AllBagsNorth customer</p>
</div></section>"""

ORG_LD = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"AllBagsNorth","url":"{SITE}","email":"{EMAIL}","description":"Custom team hockey bags with logos, names and numbers, organized compartments and a hidden AirTag pocket."}}</script>"""

page("index", "/", "Custom Team Hockey Bags with Name & Number | AllBagsNorth",
     "Custom team hockey bags for Prior Lake, SPL Loons, Shakopee Prior Lake, Edina, Shakopee and your team. Add an embroidered or iron-on name and number. From $99.99.",
f"""
<section class="hero">{RINK}<div class="wrap">
  <div>
    <span class="kicker">Custom team hockey bags</span>
    <h1>Your team.<br>Your name.<br><span class="red">Your bag.</span></h1>
    <p class="lead">Hockey bags in your team's colors with the team logo, plus your player's name and number, embroidered or iron-on. Divided compartments keep gear organized, and a hidden AirTag pocket keeps the bag from going missing.</p>
    <div class="ctas"><a class="btn" href="/shop">Shop team bags</a><a class="btn ghost" href="/order">Team order</a></div>
    <ul class="chips"><li>Team logo</li><li>Name &amp; number</li><li>AirTag pocket</li><li>Divided compartments</li></ul>
  </div>
  <div class="hero-photo">
    <img src="/assets/img/bag-white-team-logo.webp" alt="White Shakopee Prior Lake team hockey bag with an embroidered logo and black trim" width="1600" height="1200" fetchpriority="high">
    <div class="sticker">Team bags from<b>$99.99</b></div>
  </div>
</div></section>

<section class="white"><div class="wrap">
  <div class="section-head"><div><span class="kicker">Shop by team</span><h2>Pick your team</h2></div>
  <a class="btn ghost" href="/shop">All team bags</a></div>
  <div class="cards" data-products></div>
  <p class="muted" style="margin-top:24px">Don't see your team? <a href="/order">We make bags for any team or association</a> in your colors with your logo.</p>
</div></section>

<section><div class="wrap">
  <div class="section-head"><div><span class="kicker">Built for the rink</span><h2>Why players love them</h2></div></div>
  <div class="grid3">
    <div class="jersey"><span class="no" aria-hidden="true">07</span><h3>Team logo, your name</h3><p>The team logo embroidered on the side, plus the player's name and number, embroidered or iron-on.</p></div>
    <div class="jersey"><span class="no" aria-hidden="true">19</span><h3>Hidden AirTag pocket</h3><p>A hidden pocket sized for an Apple AirTag lets you track the bag at rinks, hotels and tournaments.</p></div>
    <div class="jersey"><span class="no" aria-hidden="true">99</span><h3>Divided compartments</h3><p>Padded dividers separate skates, helmet and gloves, and end pockets hold tape, a bottle and extras.</p></div>
  </div>
</div></section>

<section class="board"><div class="wrap">
  <div class="section-head"><div><span class="kicker" style="color:var(--gold)">On the ice</span><h2>Bags we've made</h2></div>
  <p class="muted">Every team gets its own colors, straps and embroidered logo.</p></div>
  <div class="gallery">
    <figure><img src="/assets/img/bag-navy-team.webp" alt="Navy Lakers Hockey bag with gold and white straps and embroidered logo" width="1280" height="960" loading="lazy"><figcaption>Lakers Hockey</figcaption></figure>
    <figure><img src="/assets/img/bag-green-team.webp" alt="Green Edina Hockey bag with gold and white straps and embroidered shield logo" width="1600" height="1200" loading="lazy"><figcaption>Edina Hockey</figcaption></figure>
    <figure><img src="/assets/img/bag-white-team-logo.webp" alt="White Shakopee Prior Lake bag with black zippers and embroidered logo" width="1600" height="1200" loading="lazy"><figcaption>Shakopee Prior Lake</figcaption></figure>
  </div>
</div></section>

<section class="white"><div class="wrap grid2">
  <img class="photo" src="/assets/img/bag-interior-dividers.webp" alt="Inside an open hockey bag showing padded dividers that create separate gear compartments" width="1280" height="960" loading="lazy">
  <div>
    <span class="kicker">Inside the bag</span>
    <h2>A spot for every piece of gear</h2>
    <p class="muted">Padded dividers split the main compartment so skates, helmet and gloves each have their own space, and wet gear stays away from clean clothes. End pockets hold tape, a water bottle and the AirTag.</p>
    <p><a class="btn" href="/shop">Shop team bags</a></p>
  </div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><div><span class="kicker">How it works</span><h2>Three periods and you're done</h2></div></div>
  <div class="scoreboard">
    <div class="period"><div class="lbl">1st period</div><div class="num">01</div><h3>Pick your team</h3><p>Choose your team's bag, or start a custom order for any team.</p></div>
    <div class="period"><div class="lbl">2nd period</div><div class="num">02</div><h3>Add name &amp; number</h3><p>Choose bag only, iron-on, or embroidered name and number.</p></div>
    <div class="period"><div class="lbl">3rd period</div><div class="num">03</div><h3>Check out</h3><p>Pay securely with card or PayPal. Reply to your confirmation email with the name and number.</p></div>
    <div class="period"><div class="lbl">Final</div><div class="num">W</div><h3>Hit the ice</h3><p>Your bag is made and ships to you, ready for the season.</p></div>
  </div>
</div></section>
{REVIEW}
{NEWSLETTER}
""", ORG_LD)

page("shop", "/shop", "Shop Team Hockey Bags | AllBagsNorth",
     "Shop custom team hockey bags for Prior Lake, SPL Loons, Shakopee Prior Lake, Edina and Shakopee. Bag only $99.99, iron-on name and number $119.99, embroidered $129.99.",
f"""
<div class="pagehead"><div class="wrap"><span class="kicker">Shop</span><h1>Team hockey bags</h1>
<p class="muted" style="max-width:40em">Pick your team, then choose bag only, iron-on name and number, or embroidered name and number. Every bag has divided compartments and a hidden AirTag pocket.</p></div></div>
<section><div class="wrap">
  <div class="cards" data-products></div>
  <div class="notice" style="margin-top:32px"><strong>Name &amp; number:</strong> after checkout, reply to your order confirmation email (or email <a href="mailto:{EMAIL}">{EMAIL}</a>) with the exact name and number to put on the bag. <strong>Different team?</strong> <a href="/order">Start a custom team order</a>.</div>
</div></section>
{REVIEW}
""")

page("about", "/about", "About AllBagsNorth | Custom Team Hockey Bags",
     "AllBagsNorth makes custom team hockey bags for youth and high school hockey associations: team colors, embroidered logos, names and numbers, and a hidden AirTag pocket.",
f"""
<div class="pagehead"><div class="wrap"><span class="kicker">About</span><h1>Made for hockey families</h1></div></div>
<section class="white"><div class="wrap grid2">
  <div class="prose">
    <h2 style="margin-top:0">Our story</h2>
    <p>AllBagsNorth makes custom team hockey bags for players and associations who care about staying organized and keeping their gear secure. The idea is simple: your bag should look like your team, and it should never go missing.</p>
    <h2>What goes into every bag</h2>
    <p><strong>Team branding:</strong> your team's colors and an embroidered logo, plus the player's name and number.</p>
    <p><strong>Smart security:</strong> a hidden pocket sized for an Apple AirTag.</p>
    <p><strong>Organized storage:</strong> padded dividers and end pockets so every piece of gear has a place.</p>
    <p><a class="btn" href="/shop">Shop team bags</a></p>
  </div>
  <img class="photo" src="/assets/img/bag-interior-green.webp" alt="Inside a green AllBagsNorth hockey bag showing the divided main compartment" width="1600" height="1200" loading="lazy">
</div></section>
{NEWSLETTER}
""")

page("order", "/order", "Team Orders & Questions | AllBagsNorth",
     "Order custom hockey bags for your whole team or association, or ask a question. Tell us your team, quantity and colors and we'll reply within one business day.",
f"""
<div class="pagehead"><div class="wrap"><span class="kicker">Team orders</span><h1>Outfit the whole team</h1>
<p class="muted" style="max-width:40em">Bags for any team or association, in your colors with your logo. Tell us what you need and we'll reply within 1 business day. Or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></div>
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
      <div><label for="item">I'm interested in</label>
        <select id="item" name="item"><option value="Team order (10+ bags)">Team order (10+ bags)</option><option value="Custom bag for my team">Custom bag for my team</option><option value="Question">Just a question</option></select></div>
      <div><label for="quantity">How many bags?</label><input id="quantity" name="quantity" type="number" min="1" value="1"></div>
    </div>
    <div class="row2">
      <div><label for="team">Team / association</label><input id="team" name="team"></div>
      <div><label for="colors">Team colors</label><input id="colors" name="colors" placeholder="e.g. navy and gold"></div>
    </div>
    <div><label for="needed_by">Needed by (optional)</label><input id="needed_by" name="needed_by" type="date"></div>
    <div><label for="message">Names, numbers, logo details or questions</label><textarea id="message" name="message"></textarea></div>
    <button class="btn" type="submit">Send</button>
  </form></div>
</div></section>
""")

page("thanks", "/thanks", "Order received | AllBagsNorth", "Thanks for your order.",
f"""
<div class="pagehead"><div class="wrap"><span class="kicker">Goal!</span><h1>Thanks for your order</h1>
<p style="max-width:40em">You'll get a confirmation email shortly. <strong>Reply to it with the exact name and number</strong> for the bag (if you chose a name/number option), or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p><a class="btn" href="/">Back to home</a></p></div></div>
""", '<meta name="robots" content="noindex">')

page("terms", "/terms", "Terms & Conditions | AllBagsNorth", "Terms and conditions for orders from AllBagsNorth.",
f"""
<div class="pagehead"><div class="wrap"><h1>Terms &amp; conditions</h1></div></div>
<section class="white"><div class="wrap prose">
  <h2>Orders</h2><p>Orders are confirmed once payment is received. Personalized bags go into production after we have the name and number for the bag.</p>
  <h2>Custom products</h2><p>Because bags are personalized, orders can't be cancelled or returned once production has started, unless the bag arrives damaged or differs from what you ordered.</p>
  <h2>Damaged or incorrect items</h2><p>If your bag arrives damaged or doesn't match your order, email <a href="mailto:{EMAIL}">{EMAIL}</a> within 14 days of delivery with photos and we'll make it right.</p>
  <h2>AirTag</h2><p>Bags include a pocket designed for an Apple AirTag. AirTags are sold separately. AirTag is a trademark of Apple Inc.; AllBagsNorth is not affiliated with Apple.</p>
  <h2>Contact</h2><p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
""")

page("privacy", "/privacy", "Privacy Policy | AllBagsNorth", "How AllBagsNorth collects and uses your information.",
f"""
<div class="pagehead"><div class="wrap"><h1>Privacy policy</h1></div></div>
<section class="white"><div class="wrap prose">
  <h2>What we collect</h2><p>When you contact us, order or join our email list, we collect the details you give us, such as your name, email address, shipping address and order details. Payments are processed by our payment providers; we do not see or store your full card number.</p>
  <h2>How we use it</h2><p>We use your information to answer questions, make and ship your order, and, if you signed up, send occasional emails about new bags and deals. We do not sell your information.</p>
  <h2>Your choices</h2><p>You can unsubscribe from emails at any time, or ask us to see or delete your information by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>Updates</h2><p>We may update this policy; the latest version is always on this page.</p>
</div></section>
""")

page("404", "/404", "Page not found | AllBagsNorth", "Page not found.",
"""<div class="pagehead"><div class="wrap"><span class="kicker">Offside</span><h1>Page not found</h1><p><a class="btn" href="/">Back to home</a></p></div></div>""",
'<meta name="robots" content="noindex">')

today = datetime.date.today().isoformat()
urls = ["/", "/shop", "/about", "/order", "/terms", "/privacy"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", sorted(p.name for p in OUT.glob("*.html")))
