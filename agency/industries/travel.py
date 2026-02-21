"""Travel & Hospitality industry template."""

INDUSTRY = {
    "name": "Travel & Hospitality",
    "slug": "travel",
    "description": "Flights, hotels, vacation packages, cruises, car rentals, travel insurance",
    "seasonality": {
        "peak": [
            {"period": "Jun-Aug", "name": "Summer Travel", "budget_multiplier": 1.3},
            {"period": "Dec-Jan", "name": "Holiday/New Year", "budget_multiplier": 1.2},
            {"period": "Mar-Apr", "name": "Spring Break", "budget_multiplier": 1.15},
        ],
        "off_peak": [
            {"period": "Sep-Nov", "name": "Fall Shoulder", "budget_multiplier": 0.85},
            {"period": "Feb", "name": "Low Season", "budget_multiplier": 0.9},
        ],
    },
    "benchmarks": {
        "google_search": {"ctr": 4.68, "cpc": 1.55, "cvr": 3.55, "roas": 4.0},
        "google_display": {"ctr": 0.47, "cpc": 0.65, "cvr": 0.77, "roas": 2.0},
        "meta_ads": {"ctr": 1.36, "cpc": 1.06, "cvr": 2.18, "roas": 3.0},
        "email": {"open_rate": 22.0, "click_rate": 3.5, "cvr": 4.0, "roas": 36.0},
    },
    "audiences": [
        "Business travelers",
        "Family vacationers",
        "Luxury travelers",
        "Budget backpackers",
        "Digital nomads",
        "Adventure seekers",
        "Honeymoon couples",
        "Solo travelers",
    ],
    "competitors": ["Booking.com", "Expedia", "Kayak", "Skyscanner", "Airbnb", "Tripadvisor"],
    "keywords_seed": [
        "cheap flights", "hotel deals", "vacation packages", "all inclusive resort",
        "last minute travel", "flight booking", "beach hotel", "travel insurance",
    ],
    "emotional_triggers": [
        "wanderlust", "escape", "adventure", "relaxation",
        "once-in-a-lifetime", "dream destination", "explore",
    ],
    "copy_rules": [
        "Use destination names in headlines",
        "Include price anchors: 'From $299'",
        "Seasonal urgency: 'Book Summer 2026 Now'",
        "Social proof: '50,000+ Happy Travelers'",
        "Aspirational imagery in descriptions",
    ],
    "kpi_priorities": ["ROAS", "CPA", "Booking Volume", "Revenue per Visitor"],
}
