/*
  AllBagsNorth product list — the ONE place to edit products, prices and payment links.
  - price: number in USD (e.g. 129). null = shows "Price coming soon" and hides the Buy button.
  - buyUrl: a Stripe Payment Link (https://buy.stripe.com/...). null = Buy button disabled.
  - image: path under /assets/img/. null = shows a placeholder.
*/
window.ABN_PRODUCTS = [
  {
    id: "player-bag",
    name: "Custom Player Hockey Bag",
    badge: "Most popular",
    price: null,
    buyUrl: null,
    image: null,
    alt: "Custom hockey bag with embroidered logo and AirTag pocket",
    bullets: [
      "Your logo, name and number",
      "Hidden AirTag pocket (AirTag not included)",
      "Separate skate, helmet and wet-gear compartments"
    ]
  },
  {
    id: "team-order",
    name: "Team Order (10+ bags)",
    badge: "Best value",
    price: null,
    priceNote: "per bag",
    buyUrl: null,
    image: null,
    alt: "A row of matching custom team hockey bags",
    bullets: [
      "Matching team colors and logo",
      "Each player's name and number",
      "Volume pricing for teams and associations"
    ]
  }
];
