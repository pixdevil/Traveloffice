"""Campaign analysis and optimization tools."""

import json
import csv
import os
from datetime import datetime, timedelta


def analyze_campaign_data(file_path: str) -> str:
    """Read and analyze campaign performance data from a CSV file."""
    if not os.path.exists(file_path):
        return json.dumps({"error": f"File not found: {file_path}"})

    campaigns = []
    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            campaigns.append(row)

    if not campaigns:
        return json.dumps({"error": "No data found in file"})

    # Calculate aggregate metrics
    total_spend = sum(float(c.get("spend", 0)) for c in campaigns)
    total_revenue = sum(float(c.get("revenue", 0)) for c in campaigns)
    total_clicks = sum(int(c.get("clicks", 0)) for c in campaigns)
    total_impressions = sum(int(c.get("impressions", 0)) for c in campaigns)
    total_conversions = sum(int(c.get("conversions", 0)) for c in campaigns)

    overall_ctr = (total_clicks / total_impressions * 100) if total_impressions else 0
    overall_cpc = (total_spend / total_clicks) if total_clicks else 0
    overall_cpa = (total_spend / total_conversions) if total_conversions else 0
    overall_roas = (total_revenue / total_spend) if total_spend else 0
    overall_cvr = (total_conversions / total_clicks * 100) if total_clicks else 0

    # Per-campaign metrics
    campaign_metrics = []
    for c in campaigns:
        impressions = int(c.get("impressions", 0))
        clicks = int(c.get("clicks", 0))
        spend = float(c.get("spend", 0))
        revenue = float(c.get("revenue", 0))
        conversions = int(c.get("conversions", 0))

        campaign_metrics.append({
            "name": c.get("campaign_name", c.get("name", "Unknown")),
            "channel": c.get("channel", "Unknown"),
            "impressions": impressions,
            "clicks": clicks,
            "spend": round(spend, 2),
            "revenue": round(revenue, 2),
            "conversions": conversions,
            "ctr": round(clicks / impressions * 100, 2) if impressions else 0,
            "cpc": round(spend / clicks, 2) if clicks else 0,
            "cpa": round(spend / conversions, 2) if conversions else 0,
            "roas": round(revenue / spend, 2) if spend else 0,
            "cvr": round(conversions / clicks * 100, 2) if clicks else 0,
        })

    # Sort by ROAS descending
    campaign_metrics.sort(key=lambda x: x["roas"], reverse=True)

    return json.dumps({
        "summary": {
            "total_campaigns": len(campaigns),
            "total_spend": round(total_spend, 2),
            "total_revenue": round(total_revenue, 2),
            "total_clicks": total_clicks,
            "total_impressions": total_impressions,
            "total_conversions": total_conversions,
            "overall_ctr": round(overall_ctr, 2),
            "overall_cpc": round(overall_cpc, 2),
            "overall_cpa": round(overall_cpa, 2),
            "overall_roas": round(overall_roas, 2),
            "overall_cvr": round(overall_cvr, 2),
        },
        "campaigns": campaign_metrics,
        "top_performers": campaign_metrics[:3],
        "underperformers": campaign_metrics[-3:],
    }, indent=2)


def calculate_marketing_metrics(
    spend: float,
    revenue: float,
    clicks: int,
    impressions: int,
    conversions: int,
    customer_lifetime_value: float = 0,
) -> str:
    """Calculate key marketing metrics from raw numbers."""
    ctr = (clicks / impressions * 100) if impressions else 0
    cpc = (spend / clicks) if clicks else 0
    cpa = (spend / conversions) if conversions else 0
    roas = (revenue / spend) if spend else 0
    cvr = (conversions / clicks * 100) if clicks else 0
    cpm = (spend / impressions * 1000) if impressions else 0

    result = {
        "metrics": {
            "CTR (Click-Through Rate)": f"{ctr:.2f}%",
            "CPC (Cost Per Click)": f"${cpc:.2f}",
            "CPA (Cost Per Acquisition)": f"${cpa:.2f}",
            "ROAS (Return on Ad Spend)": f"{roas:.2f}x",
            "CVR (Conversion Rate)": f"{cvr:.2f}%",
            "CPM (Cost Per 1000 Impressions)": f"${cpm:.2f}",
            "Total Profit": f"${revenue - spend:.2f}",
            "Profit Margin": f"{((revenue - spend) / revenue * 100):.1f}%" if revenue else "N/A",
        },
        "benchmarks": {
            "CTR": "Good" if ctr > 4 else "Average" if ctr > 2 else "Below Average",
            "CPC": "Good" if cpc < 1.5 else "Average" if cpc < 3 else "High",
            "ROAS": "Excellent" if roas > 5 else "Good" if roas > 3 else "Needs Improvement" if roas > 1 else "Losing Money",
            "CVR": "Good" if cvr > 3 else "Average" if cvr > 1.5 else "Below Average",
        },
    }

    if customer_lifetime_value > 0:
        ltv_cac_ratio = customer_lifetime_value / cpa if cpa else 0
        result["metrics"]["LTV:CAC Ratio"] = f"{ltv_cac_ratio:.2f}:1"
        result["benchmarks"]["LTV:CAC"] = (
            "Excellent" if ltv_cac_ratio > 3
            else "Healthy" if ltv_cac_ratio > 1
            else "Unsustainable"
        )

    return json.dumps(result, indent=2)


def recommend_budget_allocation(
    total_budget: float,
    channel_performance: str,
) -> str:
    """Recommend budget allocation across channels based on performance data."""
    try:
        channels = json.loads(channel_performance)
    except json.JSONDecodeError:
        return json.dumps({"error": "Invalid channel_performance JSON"})

    # Score each channel by ROAS and conversion volume
    scored_channels = []
    for ch in channels:
        roas = float(ch.get("roas", 0))
        conversions = int(ch.get("conversions", 0))
        score = roas * 0.6 + (conversions / max(1, max(int(c.get("conversions", 1)) for c in channels))) * 0.4
        scored_channels.append({**ch, "score": round(score, 3)})

    total_score = sum(c["score"] for c in scored_channels)
    if total_score == 0:
        equal_share = round(total_budget / len(scored_channels), 2)
        return json.dumps({
            "recommendation": "equal_split",
            "allocation": {c.get("channel", "Unknown"): equal_share for c in scored_channels},
            "note": "No performance data to differentiate. Starting with equal allocation.",
        }, indent=2)

    allocation = {}
    for ch in scored_channels:
        channel_name = ch.get("channel", "Unknown")
        share = ch["score"] / total_score
        allocation[channel_name] = {
            "budget": round(total_budget * share, 2),
            "percentage": round(share * 100, 1),
            "current_roas": ch.get("roas", "N/A"),
            "rationale": f"Score: {ch['score']:.3f} based on ROAS and conversion volume",
        }

    return json.dumps({"total_budget": total_budget, "allocation": allocation}, indent=2)


# Tool definitions for the Claude API
CAMPAIGN_TOOLS = [
    {
        "name": "analyze_campaign_data",
        "description": "Read and analyze campaign performance data from a CSV file. The CSV should contain columns like: campaign_name, channel, impressions, clicks, spend, revenue, conversions. Returns aggregated metrics, top performers, and underperformers.",
        "input_schema": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the campaign data CSV file",
                }
            },
            "required": ["file_path"],
        },
    },
    {
        "name": "calculate_marketing_metrics",
        "description": "Calculate key marketing metrics (CTR, CPC, CPA, ROAS, CVR, CPM, LTV:CAC) from raw campaign numbers. Also provides benchmark comparisons for the travel industry.",
        "input_schema": {
            "type": "object",
            "properties": {
                "spend": {"type": "number", "description": "Total ad spend in dollars"},
                "revenue": {"type": "number", "description": "Total revenue generated in dollars"},
                "clicks": {"type": "integer", "description": "Total number of clicks"},
                "impressions": {"type": "integer", "description": "Total number of impressions"},
                "conversions": {"type": "integer", "description": "Total number of conversions"},
                "customer_lifetime_value": {
                    "type": "number",
                    "description": "Average customer lifetime value in dollars (optional, for LTV:CAC calculation)",
                },
            },
            "required": ["spend", "revenue", "clicks", "impressions", "conversions"],
        },
    },
    {
        "name": "recommend_budget_allocation",
        "description": "Recommend how to allocate marketing budget across channels based on their performance data. Scores channels by ROAS and conversion volume.",
        "input_schema": {
            "type": "object",
            "properties": {
                "total_budget": {
                    "type": "number",
                    "description": "Total monthly marketing budget in dollars",
                },
                "channel_performance": {
                    "type": "string",
                    "description": 'JSON string array of channel objects with fields: channel, roas, conversions, spend. Example: [{"channel":"Google Ads","roas":3.5,"conversions":150,"spend":5000}]',
                },
            },
            "required": ["total_budget", "channel_performance"],
        },
    },
]

# Map tool names to functions
CAMPAIGN_TOOL_HANDLERS = {
    "analyze_campaign_data": lambda input: analyze_campaign_data(input["file_path"]),
    "calculate_marketing_metrics": lambda input: calculate_marketing_metrics(
        spend=input["spend"],
        revenue=input["revenue"],
        clicks=input["clicks"],
        impressions=input["impressions"],
        conversions=input["conversions"],
        customer_lifetime_value=input.get("customer_lifetime_value", 0),
    ),
    "recommend_budget_allocation": lambda input: recommend_budget_allocation(
        total_budget=input["total_budget"],
        channel_performance=input["channel_performance"],
    ),
}
