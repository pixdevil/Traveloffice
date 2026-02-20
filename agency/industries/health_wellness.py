"""Health & Wellness industry template."""

INDUSTRY = {
    "name": "Health & Wellness",
    "slug": "health_wellness",
    "description": "Fitness, supplements, mental health apps, telemedicine, wellness products",
    "seasonality": {
        "peak": [
            {"period": "Jan-Feb", "name": "New Year Resolutions", "budget_multiplier": 1.4},
            {"period": "May-Jun", "name": "Summer Body Prep", "budget_multiplier": 1.2},
            {"period": "Sep", "name": "Back-to-Routine", "budget_multiplier": 1.1},
        ],
        "off_peak": [
            {"period": "Nov-Dec", "name": "Holiday Indulgence", "budget_multiplier": 0.8},
            {"period": "Jul-Aug", "name": "Summer Vacation", "budget_multiplier": 0.9},
        ],
    },
    "benchmarks": {
        "google_search": {"ctr": 3.27, "cpc": 2.62, "cvr": 3.36, "roas": 4.0},
        "meta_ads": {"ctr": 1.32, "cpc": 1.32, "cvr": 2.31, "roas": 3.5},
        "email": {"open_rate": 23.0, "click_rate": 3.1, "cvr": 4.5, "roas": 38.0},
    },
    "audiences": [
        "Fitness enthusiasts",
        "Weight loss seekers",
        "Wellness beginners",
        "Chronic condition managers",
        "Mental health-focused",
        "Biohackers / optimizers",
        "Aging population",
    ],
    "competitors": ["Industry-specific competitors", "Amazon health products", "Health apps"],
    "keywords_seed": [
        "best supplements", "fitness program", "weight loss",
        "mental health app", "wellness routine", "healthy lifestyle",
        "natural remedies", "workout plan",
    ],
    "emotional_triggers": [
        "transformation", "feel your best", "science-backed",
        "natural", "clinically proven", "real results",
    ],
    "copy_rules": [
        "Comply with advertising regulations (no medical claims without evidence)",
        "Before/after framing works but must be truthful",
        "Lead with outcomes: 'Sleep better in 7 days'",
        "Use testimonials with specific, measurable results",
        "Free trial / money-back guarantee reduces friction",
    ],
    "kpi_priorities": ["CAC", "Trial-to-Subscription CVR", "Retention Rate", "LTV:CAC"],
}
