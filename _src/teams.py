"""Single source of truth for team bags. build.py turns this into assets/products.js and one SEO page per team.
Prices/variant IDs must match Hostinger Store Manager (store_01KH1J2PS98XMQVP1BE3440J5R)."""
CHANNEL = "scha_01M8R0NX99TY4SE3GSFK4XHK2X"  # Hostinger custom sales channel for this website
CDN = "https://cdn.zyrosite.com/cdn-ecommerce/store_01KH1J2PS98XMQVP1BE3440J5R/assets/"

def opts(v1, v2, v3, was=(None, None, None)):
    return [
        {"label": "Team bag", "variant": v1, "price": 109.99, "was": was[0]},
        {"label": "+ Iron-on name / number", "variant": v2, "price": 129.99, "was": was[1]},
        {"label": "+ Embroidered name / number", "variant": v3, "price": 139.99, "was": was[2]},
    ]

# In-stock plain bags (ships in 2-3 days). Set per team when the owner has shelf stock:
#   "stock": {"variant": "<variant id of the '<Team> Hockey Bag – In Stock' store product>", "qty": 3}
# or, for several colors, a list: "stock": [{"label": "black", "variant": "...", "qty": 3}, {"label": "white", ...}]
# The daily order desk keeps qty in sync with the store (the store itself blocks overselling).

TEAMS = [
    {
        "id": "prior-lake", "guard_player_image": "/assets/img/guards-player-lakers.webp", "guard_text": "LAKERS", "guard_image": "/assets/img/guards-real-lakers.webp", "slug": "prior-lake-hockey-bags", "team": "Prior Lake", "nick": "Lakers",
        "page_title": "Prior Lake Lakers Hockey Bags", "colors": ["#13294b", "#f2b81d"], "color_words": "navy, gold and white",
        "image": "/assets/img/bag-navy-team.webp",
        "alt": "Navy Prior Lake Lakers hockey bag with gold and white straps and embroidered Lakers logo",
        "options": opts("variant_01KH1J2PYJN28ZKE0973FRHVZA", "variant_01KJ5M2V0PVPX8S3ERQGXA082K", "variant_01KH1M4KSJQ09DKMDCTV967ZAV", (129.99, 139.99, 159.99)),
    },
    {
        "id": "spl-loons", "guard_player_image": "/assets/img/guards-player-loons.webp", "guard_text": "LOONS", "guard_image": "/assets/img/guards-real-loons.webp", "slug": "spl-loons-hockey-bags", "team": "SPL Loons", "nick": "SPL",
        "page_title": "SPL Loons Hockey Bags", "colors": ["#111111", "#ffffff"], "color_words": "black, white and silver",
        "image": "/assets/img/bag-spl-loons.webp",
        "alt": "White SPL Loons hockey bag with the Shakopee Prior Lake Hockey loon logo on the side",
        "options": opts("variant_01M8R1891JXH8HEWY5CSCRTQCV", "variant_01M8R18AQJ9FXSTXP55M021MG5", "variant_01M8R18C4WTDG42X49Y0F9KABV"),
        "stock": [
            {"label": "black", "variant": "variant_01M9VB3PF2DD5BJ0M7K38Z77NG", "qty": 3},
            {"label": "white", "variant": "variant_01M9VB3QWHBQCNPBAVCBYD2BWA", "qty": 1},
            {"label": "red", "variant": "variant_01M9VB3SAPF3G71Z1BW7PG2E58", "qty": 1},
        ],
    },
    {
        "id": "edina", "guard_player_image": "/assets/img/guards-player-edina.webp", "guard_text": "HORNETS", "guard_image": "/assets/img/guards-real-hornets.webp", "slug": "edina-hockey-bags", "team": "Edina", "nick": "Hockey",
        "page_title": "Edina Hockey Bags", "colors": ["#1f8a3b", "#f2c230"], "color_words": "green, gold and white",
        "image": "/assets/img/bag-edina-real.webp",
        "alt": "Green Edina Hockey bag with gold and white straps and embroidered shield logo",
        "options": opts("variant_01KJ5MY58K1S9S1C2NY7HVQH9D", "variant_01KJ5N1FVDQZW337HBC09EAJWV", "variant_01KJ5N5JX36RMQPQ0CEMXWTCX0", (129.99, 139.99, 159.99)),
        "stock": {"variant": "variant_01M9VB3TKSG7ARRHWB4HKQDC0E", "qty": 1},
    },
    {
        "id": "shakopee-sabers", "guard_player_image": "/assets/img/guards-player-sabers.webp", "guard_text": "SABERS", "guard_image": "/assets/img/guards-real-sabers.webp", "slug": "shakopee-sabers-hockey-bags", "team": "Shakopee", "nick": "Sabers",
        "page_title": "Shakopee Sabers Hockey Bags", "colors": ["#b3121b", "#111111"], "color_words": "team colors",
        "image": "/assets/img/bag-shakopee-sabers.webp", "fit": "contain",
        "alt": "Shakopee Sabers custom hockey bag with team logo",
        "options": opts("variant_01KJ5NFSC0RVH9ZB4M8NMG8519", "variant_01KJ5N993PD31N6BQP3SDRWVZ6", "variant_01KJ5NK4RJN9A34AT1A2AXPDAF", (129.99, 139.99, 159.99)),
    },
]


# Custom skate guards (made to order, ship with the next factory order). Prices in USD.
GUARDS = {
    "addon": {"price": 29.99, "product": "prod_01M8RX081W53ZMTFZGFQ2Y1D6S",
              "sizes": {"Youth": "variant_01M8RX0CB4JDKH81HM6J0N31TX", "Adult": "variant_01M8RX0P86PX4943P5G90ZKAG0"}},
    "solo":  {"price": 34.99, "product": "prod_01M8RX097JD2BJDQ69S5GT90G4",
              "sizes": {"Youth": "variant_01M8RX0DMPEZ0BEH1BD2778V54", "Adult": "variant_01M8RX0QHFWWZTP7QDS2PNYC71"}},
}

# Required "name / number" custom fields left over from the old Website Builder products.
# The store rejects checkout for these variants unless a value is sent (site.js fills it
# with the name/number typed on the card), so keep this map in sync with the store.
CUSTOM_FIELDS = {
    "variant_01KJ5M2V0PVPX8S3ERQGXA082K": "pcf_01KJ5M2TXNYC73SD74AJDZ0ER3",  # Prior Lake iron-on
    "variant_01KH1M4KSJQ09DKMDCTV967ZAV": "pcf_01KH4MYJ2A1R3C1PTQ948HTSGN",  # Prior Lake embroidered
    "variant_01KJ5N1FVDQZW337HBC09EAJWV": "pcf_01KJ5N27D8WNH13T4T0FMXV4N6",  # Edina iron-on
    "variant_01KJ5N5JX36RMQPQ0CEMXWTCX0": "pcf_01KJ5N6EX3QXR2BS8VJR4YRHGE",  # Edina embroidered
}
