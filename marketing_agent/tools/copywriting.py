"""Ad copy generation and content creation tools."""

import json
from datetime import datetime


CHANNEL_SPECS = {
    "google_search": {
        "headlines": {"count": 3, "max_chars": 30},
        "descriptions": {"count": 2, "max_chars": 90},
        "display_url_paths": {"count": 2, "max_chars": 15},
    },
    "google_responsive_search": {
        "headlines": {"count": 15, "max_chars": 30},
        "descriptions": {"count": 4, "max_chars": 90},
    },
    "meta_primary_text": {"max_chars": 125},
    "meta_headline": {"max_chars": 40},
    "meta_description": {"max_chars": 125},
    "meta_link_description": {"max_chars": 30},
}


def get_ad_specs(channel: str) -> str:
    """Get ad copy specifications and character limits for a given advertising channel."""
    channel_key = channel.lower().replace(" ", "_").replace("-", "_")

    specs = {
        "google_search": {
            "channel": "Google Search Ads",
            "format": {
                "headlines": "Up to 15 headlines, max 30 characters each",
                "descriptions": "Up to 4 descriptions, max 90 characters each",
                "display_url": "2 path fields, max 15 characters each",
            },
            "best_practices": [
                "Include primary keyword in Headline 1",
                "Use numbers and statistics when possible",
                "Include a clear CTA in at least one headline",
                "Use all available headline and description slots",
                "Pin your best headline to position 1",
            ],
            "travel_tips": [
                "Include destination names in headlines",
                "Use price points: 'From $299' performs well",
                "Seasonal urgency: 'Book Summer 2026 Now'",
                "Social proof: '50,000+ Happy Travelers'",
            ],
        },
        "meta": {
            "channel": "Meta (Facebook/Instagram) Ads",
            "format": {
                "primary_text": "Main ad text, max 125 chars (shows before 'See More')",
                "headline": "Below image, max 40 characters",
                "description": "Below headline, max 125 characters",
                "link_description": "Max 30 characters",
            },
            "best_practices": [
                "Lead with the hook in first line of primary text",
                "Use emojis sparingly but strategically",
                "Short paragraphs, easy to scan",
                "Include social proof or urgency",
                "Match ad copy tone to creative visual",
            ],
            "travel_tips": [
                "Use dreamy, aspirational language",
                "Highlight unique experiences over features",
                "UGC-style copy outperforms polished copy",
                "Location tags boost travel ad relevance",
            ],
        },
        "email": {
            "channel": "Email Marketing",
            "format": {
                "subject_line": "Max 50 characters for mobile optimization",
                "preview_text": "40-130 characters",
                "body": "300-500 words for promotional, 100-200 for transactional",
            },
            "best_practices": [
                "Personalize subject lines with recipient name or destination",
                "Create urgency without being spammy",
                "Single clear CTA per email",
                "Mobile-first design (60%+ open on mobile)",
            ],
            "travel_tips": [
                "Trip countdown subject lines drive opens",
                "Include weather/temperature at destination",
                "Post-booking cross-sell has highest CVR",
            ],
        },
    }

    # Try exact match, then partial match
    if channel_key in specs:
        return json.dumps(specs[channel_key], indent=2)

    for key, spec in specs.items():
        if key in channel_key or channel_key in key:
            return json.dumps(spec, indent=2)

    return json.dumps({
        "error": f"Unknown channel: {channel}",
        "available_channels": list(specs.keys()),
    }, indent=2)


def generate_copy_brief(
    product: str,
    audience: str,
    channel: str,
    goal: str,
    tone: str = "professional yet adventurous",
) -> str:
    """Generate a structured creative brief for ad copy production."""
    brief = {
        "creative_brief": {
            "product": product,
            "target_audience": audience,
            "channel": channel,
            "campaign_goal": goal,
            "brand_voice": tone,
            "generated_at": datetime.now().isoformat(),
        },
        "guidelines": {
            "dos": [
                f"Speak directly to {audience}",
                "Use active voice and strong verbs",
                "Include specific numbers and details",
                "Create urgency without false scarcity",
                "Highlight unique value propositions",
            ],
            "donts": [
                "Don't use generic travel cliches without adding value",
                "Don't make claims without backing them up",
                "Don't use ALL CAPS excessively",
                "Don't ignore character limits for the channel",
                "Don't forget the CTA",
            ],
        },
        "ab_testing_plan": {
            "round_1": "Test headline variations (emotional vs. rational appeal)",
            "round_2": "Test CTA variations (urgency vs. benefit-driven)",
            "round_3": "Test offer framing (discount vs. value-add)",
            "minimum_sample": "1000 impressions per variant before calling a winner",
            "confidence_level": "95% statistical significance",
        },
    }

    return json.dumps(brief, indent=2)


COPYWRITING_TOOLS = [
    {
        "name": "get_ad_specs",
        "description": "Get ad copy specifications, character limits, and best practices for a specific advertising channel (google_search, meta, email). Includes travel-industry-specific tips.",
        "input_schema": {
            "type": "object",
            "properties": {
                "channel": {
                    "type": "string",
                    "description": "Advertising channel: 'google_search', 'meta', or 'email'",
                }
            },
            "required": ["channel"],
        },
    },
    {
        "name": "generate_copy_brief",
        "description": "Generate a structured creative brief for ad copy production. Includes guidelines, dos/don'ts, and an A/B testing plan.",
        "input_schema": {
            "type": "object",
            "properties": {
                "product": {"type": "string", "description": "Product or service to promote"},
                "audience": {"type": "string", "description": "Target audience description"},
                "channel": {"type": "string", "description": "Advertising channel"},
                "goal": {"type": "string", "description": "Campaign goal (e.g., conversions, brand awareness)"},
                "tone": {
                    "type": "string",
                    "description": "Brand voice/tone (default: professional yet adventurous)",
                },
            },
            "required": ["product", "audience", "channel", "goal"],
        },
    },
]

COPYWRITING_TOOL_HANDLERS = {
    "get_ad_specs": lambda input: get_ad_specs(input["channel"]),
    "generate_copy_brief": lambda input: generate_copy_brief(
        product=input["product"],
        audience=input["audience"],
        channel=input["channel"],
        goal=input["goal"],
        tone=input.get("tone", "professional yet adventurous"),
    ),
}
