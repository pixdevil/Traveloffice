"""E-commerce / DTC industry template."""

INDUSTRY = {
    "name": "E-commerce / DTC",
    "slug": "ecommerce",
    "description": "Online retail, direct-to-consumer brands, marketplaces, dropshipping",
    "seasonality": {
        "peak": [
            {"period": "Nov-Dec", "name": "Holiday/BFCM", "budget_multiplier": 1.5},
            {"period": "Jan", "name": "New Year Sales", "budget_multiplier": 1.2},
            {"period": "Jul", "name": "Prime Day / Summer Sales", "budget_multiplier": 1.15},
        ],
        "off_peak": [
            {"period": "Feb-Mar", "name": "Post-Holiday Slump", "budget_multiplier": 0.8},
            {"period": "Aug-Sep", "name": "Back-to-School Transition", "budget_multiplier": 0.9},
        ],
    },
    "benchmarks": {
        "google_search": {"ctr": 5.2, "cpc": 1.16, "cvr": 2.81, "roas": 5.0},
        "google_shopping": {"ctr": 1.91, "cpc": 0.66, "cvr": 1.91, "roas": 6.0},
        "meta_ads": {"ctr": 1.61, "cpc": 0.70, "cvr": 1.85, "roas": 4.0},
        "email": {"open_rate": 18.0, "click_rate": 2.6, "cvr": 5.0, "roas": 42.0},
    },
    "audiences": [
        "First-time buyers",
        "Repeat customers",
        "Cart abandoners",
        "Lookalike audiences",
        "High-AOV customers",
        "Discount shoppers",
        "Brand loyalists",
    ],
    "competitors": ["Amazon", "Shopify brands", "Walmart.com", "Target.com", "Niche DTC competitors"],
    "keywords_seed": [
        "buy online", "best price", "free shipping", "discount code",
        "product reviews", "comparison", "deals", "sale",
    ],
    "emotional_triggers": [
        "limited stock", "trending now", "bestseller",
        "customer favorite", "exclusive", "save today",
    ],
    "copy_rules": [
        "Lead with the offer or discount",
        "Include free shipping threshold",
        "Show star ratings and review count",
        "Urgency: 'Only X left' or 'Sale ends tonight'",
        "Social proof: 'Rated 4.8/5 by 10,000+ customers'",
    ],
    "kpi_priorities": ["ROAS", "AOV", "Customer Acquisition Cost", "LTV:CAC Ratio"],
}
