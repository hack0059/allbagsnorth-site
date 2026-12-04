# allbagsnorth.com

Static website for AllBagsNorth (custom hockey bags), hosted on Hostinger.

- Edit products, prices and Stripe Payment Links in `assets/products.js`.
- Edit page content in `_src/build.py`, then run `python3 _src/build.py` to regenerate the HTML, sitemap and robots.txt.
  The build needs `pip install beautifulsoup4 pillow`; it inlines `assets/style.css` into every page and makes an 800px phone copy (`NAME-800.webp`) of each large photo in `assets/img`.
- `send.php` emails the contact/team-order form and newsletter signups to support@allbagsnorth.com.
- Pushing to `main` is deployed to Hostinger.
