"""Reporting and analytics tools."""

import json
import csv
import os
from datetime import datetime


def generate_performance_report(
    period: str,
    channels: str,
    metrics: str,
) -> str:
    """Generate a structured performance report template with KPIs and benchmarks."""
    try:
        channel_list = json.loads(channels)
    except json.JSONDecodeError:
        channel_list = [c.strip() for c in channels.split(",")]

    try:
        metrics_data = json.loads(metrics)
    except json.JSONDecodeError:
        metrics_data = {}

    # Travel industry benchmarks
    benchmarks = {
        "Google Search": {"ctr": 4.68, "cpc": 1.55, "cvr": 3.55, "roas": 4.0},
        "Google Display": {"ctr": 0.47, "cpc": 0.65, "cvr": 0.77, "roas": 2.0},
        "Meta Ads": {"ctr": 1.36, "cpc": 1.06, "cvr": 2.18, "roas": 3.0},
        "Email": {"open_rate": 22.0, "click_rate": 3.5, "cvr": 4.0, "roas": 36.0},
        "SEO": {"ctr": 3.17, "cvr": 2.4, "roas": 10.0},
    }

    report = {
        "report": {
            "title": f"Performance Marketing Report — {period}",
            "generated_at": datetime.now().isoformat(),
            "period": period,
        },
        "channels": {},
        "overall_metrics": metrics_data if metrics_data else "No metrics provided — populate with actual data",
    }

    for channel in channel_list:
        benchmark = benchmarks.get(channel, benchmarks.get("Google Search", {}))
        report["channels"][channel] = {
            "benchmarks": benchmark,
            "status": "Populate with actual performance data",
            "kpis_to_track": [
                "Impressions", "Clicks", "CTR", "CPC",
                "Conversions", "CVR", "Spend", "Revenue", "ROAS",
            ],
        }

    report["action_items_template"] = [
        "[HIGH] <What to do> — Expected impact: <metric improvement>",
        "[MEDIUM] <What to do> — Expected impact: <metric improvement>",
        "[LOW] <What to do> — Expected impact: <metric improvement>",
    ]

    report["next_period_goals"] = {
        "instructions": "Set SMART goals based on this period's performance",
        "example": {
            "goal": "Increase Google Search ROAS from 3.2x to 4.0x",
            "specific": "Optimize top 10 campaigns by pausing low-ROAS keywords",
            "measurable": "Track ROAS weekly in dashboard",
            "achievable": "Based on 15% improvement in similar campaigns last quarter",
            "relevant": "Directly improves profitability",
            "time_bound": "By end of next reporting period",
        },
    }

    return json.dumps(report, indent=2)


def create_content_calendar(
    platform: str,
    weeks: int = 4,
    posts_per_week: int = 5,
    theme: str = "general travel",
) -> str:
    """Create a content calendar template for social media or blog content."""
    content_types = {
        "instagram": [
            "Destination Spotlight (Carousel)",
            "Travel Tip (Reel)",
            "Customer Story (UGC Repost)",
            "Deal/Offer Announcement",
            "Behind the Scenes",
            "Poll/Question (Story)",
            "Trending Audio Reel",
        ],
        "facebook": [
            "Blog Post Share",
            "Deal Announcement",
            "Customer Review Highlight",
            "Destination Guide (Album)",
            "Live Q&A Session",
            "Contest/Giveaway",
        ],
        "twitter": [
            "Travel Tip Thread",
            "Deal Alert",
            "Industry News Commentary",
            "Customer Shoutout",
            "Poll",
            "Destination Fact",
        ],
        "linkedin": [
            "Industry Insight",
            "Company Update",
            "Team Spotlight",
            "Thought Leadership",
            "Partnership Announcement",
        ],
        "blog": [
            "Destination Guide (2000+ words)",
            "Listicle (Top 10...)",
            "How-to Guide",
            "Comparison Article",
            "Seasonal Content",
            "Customer Story / Case Study",
        ],
    }

    platform_lower = platform.lower()
    types = content_types.get(platform_lower, content_types["instagram"])

    calendar = {
        "platform": platform,
        "theme": theme,
        "total_weeks": weeks,
        "posts_per_week": posts_per_week,
        "weeks": [],
    }

    for week_num in range(1, weeks + 1):
        week = {
            "week": week_num,
            "posts": [],
        }
        for post_num in range(1, posts_per_week + 1):
            content_type = types[(week_num * posts_per_week + post_num) % len(types)]
            week["posts"].append({
                "day": post_num,
                "content_type": content_type,
                "topic": f"[Fill: {theme} related topic]",
                "copy": "[Draft copy here]",
                "visual": "[Describe visual/creative needed]",
                "cta": "[Call to action]",
                "hashtags": "[Add relevant hashtags]",
                "status": "planned",
            })
        calendar["weeks"].append(week)

    calendar["best_posting_times"] = {
        "instagram": "Tue-Fri, 10am-1pm or 7-9pm",
        "facebook": "Wed-Fri, 1-4pm",
        "twitter": "Mon-Fri, 9am-12pm",
        "linkedin": "Tue-Thu, 8-10am",
    }.get(platform_lower, "Test different times for your audience")

    return json.dumps(calendar, indent=2)


def export_report_csv(report_data: str, output_path: str) -> str:
    """Export report data to a CSV file."""
    try:
        data = json.loads(report_data)
    except json.JSONDecodeError:
        return json.dumps({"error": "Invalid JSON report data"})

    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    if isinstance(data, list) and len(data) > 0:
        fieldnames = list(data[0].keys())
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    elif isinstance(data, dict):
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Key", "Value"])
            for key, value in data.items():
                writer.writerow([key, json.dumps(value) if isinstance(value, (dict, list)) else value])
    else:
        return json.dumps({"error": "Data must be a list of objects or a dictionary"})

    return json.dumps({
        "status": "success",
        "output_path": output_path,
        "rows_written": len(data) if isinstance(data, list) else len(data.keys()),
    }, indent=2)


REPORTING_TOOLS = [
    {
        "name": "generate_performance_report",
        "description": "Generate a structured performance marketing report template with KPIs, benchmarks for the travel industry, and action item templates.",
        "input_schema": {
            "type": "object",
            "properties": {
                "period": {"type": "string", "description": "Reporting period, e.g., 'January 2026', 'Q1 2026', 'Week of Feb 10'"},
                "channels": {"type": "string", "description": "JSON array of channel names or comma-separated list. E.g., '[\"Google Search\",\"Meta Ads\",\"Email\"]'"},
                "metrics": {"type": "string", "description": "JSON object with actual performance metrics to include. E.g., '{\"total_spend\": 10000, \"total_revenue\": 35000}'"},
            },
            "required": ["period", "channels"],
        },
    },
    {
        "name": "create_content_calendar",
        "description": "Create a content calendar template for social media or blog content. Includes content types, posting schedule, and best practices for the travel industry.",
        "input_schema": {
            "type": "object",
            "properties": {
                "platform": {"type": "string", "description": "Platform: 'instagram', 'facebook', 'twitter', 'linkedin', or 'blog'"},
                "weeks": {"type": "integer", "description": "Number of weeks to plan (default: 4)"},
                "posts_per_week": {"type": "integer", "description": "Number of posts per week (default: 5)"},
                "theme": {"type": "string", "description": "Content theme (e.g., 'summer travel deals', 'adventure travel', 'luxury escapes')"},
            },
            "required": ["platform"],
        },
    },
    {
        "name": "export_report_csv",
        "description": "Export report data from JSON to a CSV file for sharing or importing into spreadsheets.",
        "input_schema": {
            "type": "object",
            "properties": {
                "report_data": {"type": "string", "description": "JSON string of report data to export"},
                "output_path": {"type": "string", "description": "File path for the output CSV file"},
            },
            "required": ["report_data", "output_path"],
        },
    },
]

REPORTING_TOOL_HANDLERS = {
    "generate_performance_report": lambda input: generate_performance_report(
        period=input["period"],
        channels=input["channels"],
        metrics=input.get("metrics", "{}"),
    ),
    "create_content_calendar": lambda input: create_content_calendar(
        platform=input["platform"],
        weeks=input.get("weeks", 4),
        posts_per_week=input.get("posts_per_week", 5),
        theme=input.get("theme", "general travel"),
    ),
    "export_report_csv": lambda input: export_report_csv(
        report_data=input["report_data"],
        output_path=input["output_path"],
    ),
}
