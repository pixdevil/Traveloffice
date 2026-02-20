"""SaaS / B2B industry template."""

INDUSTRY = {
    "name": "SaaS / B2B",
    "slug": "saas",
    "description": "Software as a service, B2B platforms, developer tools, enterprise software",
    "seasonality": {
        "peak": [
            {"period": "Jan-Feb", "name": "New Year Budgets", "budget_multiplier": 1.2},
            {"period": "Sep-Oct", "name": "Q4 Budget Planning", "budget_multiplier": 1.15},
        ],
        "off_peak": [
            {"period": "Jun-Aug", "name": "Summer Slowdown", "budget_multiplier": 0.85},
            {"period": "Dec", "name": "Holiday Freeze", "budget_multiplier": 0.8},
        ],
    },
    "benchmarks": {
        "google_search": {"ctr": 3.17, "cpc": 3.33, "cvr": 3.04, "roas": 5.0},
        "linkedin_ads": {"ctr": 0.44, "cpc": 5.26, "cvr": 2.35, "roas": 3.0},
        "meta_ads": {"ctr": 0.90, "cpc": 1.68, "cvr": 1.20, "roas": 2.5},
        "email": {"open_rate": 25.0, "click_rate": 4.1, "cvr": 3.0, "roas": 40.0},
    },
    "audiences": [
        "C-suite decision makers",
        "IT managers",
        "Department heads",
        "Individual contributors (bottoms-up adoption)",
        "Startup founders",
        "Enterprise procurement",
        "Free tier / trial users",
    ],
    "competitors": ["Industry-specific competitors", "Horizontal platforms", "Point solutions"],
    "keywords_seed": [
        "best software for", "platform comparison", "alternative to",
        "enterprise solution", "free trial", "pricing", "demo", "integration",
    ],
    "emotional_triggers": [
        "save time", "reduce costs", "scale faster",
        "eliminate manual work", "trusted by teams at", "ROI in weeks",
    ],
    "copy_rules": [
        "Lead with the business outcome, not the feature",
        "Include specific ROI metrics: 'Save 10 hours/week'",
        "Social proof: logos of well-known customers",
        "CTA should be low-friction: 'Start Free Trial' > 'Buy Now'",
        "Address the buyer AND the user (often different people)",
    ],
    "kpi_priorities": ["Pipeline Value", "CAC", "Trial-to-Paid CVR", "MRR Growth", "LTV:CAC"],
}
