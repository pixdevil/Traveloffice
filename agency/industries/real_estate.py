"""Real Estate industry template."""

INDUSTRY = {
    "name": "Real Estate",
    "slug": "real_estate",
    "description": "Residential & commercial real estate, property management, mortgage, rentals",
    "seasonality": {
        "peak": [
            {"period": "Mar-Jun", "name": "Spring Buying Season", "budget_multiplier": 1.3},
            {"period": "Sep-Oct", "name": "Fall Market", "budget_multiplier": 1.1},
        ],
        "off_peak": [
            {"period": "Nov-Feb", "name": "Winter Slowdown", "budget_multiplier": 0.8},
            {"period": "Jul-Aug", "name": "Summer Vacation Dip", "budget_multiplier": 0.9},
        ],
    },
    "benchmarks": {
        "google_search": {"ctr": 3.71, "cpc": 2.37, "cvr": 2.47, "roas": 5.0},
        "meta_ads": {"ctr": 1.08, "cpc": 1.81, "cvr": 1.57, "roas": 3.5},
        "email": {"open_rate": 21.0, "click_rate": 3.6, "cvr": 2.5, "roas": 30.0},
    },
    "audiences": [
        "First-time homebuyers",
        "Upsizing families",
        "Downsizing empty nesters",
        "Real estate investors",
        "Commercial tenants",
        "Renters looking to buy",
        "Relocation buyers",
    ],
    "competitors": ["Zillow", "Realtor.com", "Redfin", "Trulia", "Local brokerages"],
    "keywords_seed": [
        "homes for sale", "houses near me", "real estate agent",
        "mortgage rates", "apartments for rent", "property listing",
        "open house", "home value estimate",
    ],
    "emotional_triggers": [
        "dream home", "investment", "community",
        "fresh start", "perfect neighborhood", "move-in ready",
    ],
    "copy_rules": [
        "Always include location specifics (neighborhood, city)",
        "Lead with lifestyle benefits, not just specs",
        "Include price range or 'Starting from' anchors",
        "Virtual tour / video content outperforms static images",
        "Urgency: 'Just Listed' or 'Open House This Weekend'",
    ],
    "kpi_priorities": ["Cost Per Lead", "Lead-to-Showing Rate", "Showing-to-Close Rate", "Revenue per Lead"],
}
