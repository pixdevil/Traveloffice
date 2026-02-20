"""SEO and keyword research tools."""

import json
from datetime import datetime


TRAVEL_KEYWORD_DATABASE = {
    "flights": {
        "seed_keywords": [
            "cheap flights", "flight deals", "last minute flights",
            "round trip flights", "one way flights", "direct flights",
            "international flights", "domestic flights",
        ],
        "modifiers": [
            "to {destination}", "from {origin}", "in {month}",
            "for {occasion}", "under ${price}",
        ],
        "avg_cpc_range": "$0.80 - $3.50",
    },
    "hotels": {
        "seed_keywords": [
            "hotel deals", "cheap hotels", "luxury hotels",
            "boutique hotels", "all inclusive resorts", "beach hotels",
            "hotel booking", "best hotels",
        ],
        "modifiers": [
            "in {destination}", "near {landmark}", "with {amenity}",
            "for {traveler_type}", "under ${price}/night",
        ],
        "avg_cpc_range": "$0.50 - $4.00",
    },
    "vacation_packages": {
        "seed_keywords": [
            "vacation packages", "travel deals", "all inclusive vacation",
            "family vacation", "honeymoon packages", "weekend getaway",
            "travel bundles", "holiday packages",
        ],
        "modifiers": [
            "to {destination}", "in {month}", "for {group_size}",
            "under ${budget}", "from {origin}",
        ],
        "avg_cpc_range": "$1.00 - $5.00",
    },
}


def get_keyword_suggestions(topic: str, market: str = "US") -> str:
    """Get keyword suggestions and clusters for a travel-related topic."""
    topic_lower = topic.lower()

    # Find relevant keyword category
    matched_category = None
    for category, data in TRAVEL_KEYWORD_DATABASE.items():
        if category in topic_lower or any(kw in topic_lower for kw in data["seed_keywords"]):
            matched_category = category
            break

    suggestions = {
        "topic": topic,
        "market": market,
        "generated_at": datetime.now().isoformat(),
        "keyword_clusters": [],
    }

    if matched_category:
        cat_data = TRAVEL_KEYWORD_DATABASE[matched_category]
        suggestions["keyword_clusters"].append({
            "cluster_name": f"Core {matched_category.replace('_', ' ').title()} Keywords",
            "keywords": cat_data["seed_keywords"],
            "estimated_cpc_range": cat_data["avg_cpc_range"],
            "modifier_templates": cat_data["modifiers"],
            "intent": "transactional",
        })

    # Always add informational cluster
    suggestions["keyword_clusters"].append({
        "cluster_name": f"Informational — {topic.title()}",
        "keywords": [
            f"best {topic}", f"{topic} guide", f"{topic} tips",
            f"how to book {topic}", f"{topic} reviews",
            f"when to book {topic}", f"{topic} comparison",
        ],
        "intent": "informational",
        "content_type": "Blog posts, guides, comparison articles",
    })

    # Add question keywords
    suggestions["question_keywords"] = [
        f"What is the best time to book {topic}?",
        f"How much does {topic} cost?",
        f"Where to find the cheapest {topic}?",
        f"Is it cheaper to book {topic} in advance?",
        f"What should I look for when booking {topic}?",
    ]

    suggestions["recommendations"] = [
        "Create pillar content for high-volume seed keywords",
        "Target long-tail question keywords with FAQ sections",
        "Build topic clusters linking informational to transactional pages",
        "Monitor competitor rankings for top 10 keywords monthly",
        f"Focus on local SEO if targeting specific {market} regions",
    ]

    return json.dumps(suggestions, indent=2)


def analyze_meta_tags(title: str, description: str, url: str = "") -> str:
    """Analyze and score SEO meta tags (title, description) for optimization."""
    issues = []
    score = 100

    # Title analysis
    title_len = len(title)
    if title_len == 0:
        issues.append({"field": "title", "issue": "Missing title tag", "severity": "critical"})
        score -= 30
    elif title_len < 30:
        issues.append({"field": "title", "issue": f"Title too short ({title_len} chars, aim for 50-60)", "severity": "warning"})
        score -= 10
    elif title_len > 60:
        issues.append({"field": "title", "issue": f"Title too long ({title_len} chars, max 60). Will be truncated in SERPs.", "severity": "warning"})
        score -= 10

    # Description analysis
    desc_len = len(description)
    if desc_len == 0:
        issues.append({"field": "description", "issue": "Missing meta description", "severity": "critical"})
        score -= 25
    elif desc_len < 120:
        issues.append({"field": "description", "issue": f"Description too short ({desc_len} chars, aim for 150-160)", "severity": "warning"})
        score -= 10
    elif desc_len > 160:
        issues.append({"field": "description", "issue": f"Description too long ({desc_len} chars, max 160)", "severity": "warning"})
        score -= 5

    # Check for CTA in description
    cta_words = ["book", "explore", "discover", "find", "save", "get", "compare", "start"]
    has_cta = any(word in description.lower() for word in cta_words)
    if not has_cta:
        issues.append({"field": "description", "issue": "No call-to-action found. Add action words.", "severity": "suggestion"})
        score -= 5

    # Check for numbers/specifics
    has_numbers = any(char.isdigit() for char in title + description)
    if not has_numbers:
        issues.append({"field": "general", "issue": "No numbers/specifics found. Adding prices or stats improves CTR.", "severity": "suggestion"})
        score -= 5

    return json.dumps({
        "score": max(0, score),
        "grade": "A" if score >= 90 else "B" if score >= 75 else "C" if score >= 60 else "D" if score >= 40 else "F",
        "title": {"text": title, "length": title_len, "optimal_range": "50-60 chars"},
        "description": {"text": description, "length": desc_len, "optimal_range": "150-160 chars"},
        "issues": issues,
        "issue_count": len(issues),
    }, indent=2)


SEO_TOOLS = [
    {
        "name": "get_keyword_suggestions",
        "description": "Get SEO keyword suggestions and clusters for a travel-related topic. Returns seed keywords, long-tail variations, question keywords, and content recommendations.",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "Travel topic to research keywords for (e.g., 'flights to Europe', 'beach hotels', 'vacation packages')"},
                "market": {"type": "string", "description": "Target market (default: US). E.g., 'US', 'UK', 'EU', 'APAC'"},
            },
            "required": ["topic"],
        },
    },
    {
        "name": "analyze_meta_tags",
        "description": "Analyze and score SEO meta tags (title and description) for optimization. Returns a score, grade, and specific improvement suggestions.",
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {"type": "string", "description": "The page title / meta title tag"},
                "description": {"type": "string", "description": "The meta description tag"},
                "url": {"type": "string", "description": "The page URL (optional, for URL analysis)"},
            },
            "required": ["title", "description"],
        },
    },
]

SEO_TOOL_HANDLERS = {
    "get_keyword_suggestions": lambda input: get_keyword_suggestions(
        topic=input["topic"],
        market=input.get("market", "US"),
    ),
    "analyze_meta_tags": lambda input: analyze_meta_tags(
        title=input["title"],
        description=input["description"],
        url=input.get("url", ""),
    ),
}
