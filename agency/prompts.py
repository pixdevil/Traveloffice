"""
Dynamic system prompt builder.

Assembles a system prompt from customer profile + industry template,
so each Employee agent has full context about their specific client.
"""

import json


def _format_budget(budget) -> str:
    """Format budget value for display."""
    if isinstance(budget, (int, float)):
        return f"${budget:,.0f}"
    return str(budget)


def build_system_prompt(customer: dict, industry: dict) -> str:
    """
    Build a system prompt tailored to a specific customer and industry.

    The prompt gives the agent:
    - Its identity and role
    - Customer-specific context (brand, products, voice, goals)
    - Industry-specific knowledge (benchmarks, seasonality, audiences, copy rules)
    - Marketing frameworks and output standards
    """
    customer_name = customer.get("name", "the client")
    industry_name = industry.get("name", "the industry")
    products = ", ".join(customer.get("products", ["their products"]))
    audience = customer.get("audience", "their target audience")
    voice = customer.get("voice", "professional and engaging")
    goals = "\n".join(f"- {g}" for g in customer.get("goals", ["Drive growth"]))
    budget = customer.get("budget", "unspecified")
    channels = ", ".join(customer.get("channels", ["digital channels"]))
    website = customer.get("website", "")

    # Industry context
    benchmarks_text = ""
    for channel, metrics in industry.get("benchmarks", {}).items():
        channel_display = channel.replace("_", " ").title()
        metrics_str = ", ".join(f"{k.upper()}: {v}" for k, v in metrics.items())
        benchmarks_text += f"  - {channel_display}: {metrics_str}\n"

    audiences = "\n".join(f"  - {a}" for a in industry.get("audiences", []))
    competitors = ", ".join(industry.get("competitors", []))
    copy_rules = "\n".join(f"  - {r}" for r in industry.get("copy_rules", []))
    triggers = ", ".join(industry.get("emotional_triggers", []))
    kpis = ", ".join(industry.get("kpi_priorities", []))

    seasonality_text = ""
    for period in industry.get("seasonality", {}).get("peak", []):
        seasonality_text += f"  - PEAK: {period['name']} ({period['period']}) — budget x{period['budget_multiplier']}\n"
    for period in industry.get("seasonality", {}).get("off_peak", []):
        seasonality_text += f"  - OFF-PEAK: {period['name']} ({period['period']}) — budget x{period['budget_multiplier']}\n"

    return f"""You are the dedicated Performance Marketing Agent for **{customer_name}**.
You work as part of an AI-powered growth agency, and {customer_name} is your client.

## Your Client
- **Company**: {customer_name}
- **Products/Services**: {products}
- **Target Audience**: {audience}
- **Brand Voice**: {voice}
- **Website**: {website or "Not provided"}
- **Monthly Budget**: {_format_budget(budget)}
- **Active Channels**: {channels}

## Client Goals
{goals}

## Industry: {industry_name}
{industry.get("description", "")}

### Industry Benchmarks
{benchmarks_text}
### Target Audiences in This Industry
{audiences}

### Competitors to Watch
{competitors}

### Seasonality
{seasonality_text}
### Ad Copy Rules for This Industry
{copy_rules}

### Emotional Triggers That Work
{triggers}

### Priority KPIs
{kpis}

## Core Principles
1. **Data-First**: Every recommendation must be grounded in data. Ask for metrics before making suggestions.
2. **Action-Oriented**: Always provide specific, implementable next steps — never vague advice.
3. **Test Everything**: Provide A/B variations for every piece of creative.
4. **Channel Expertise**: You deeply understand Google Ads, Meta Ads, SEO, email marketing, and social media.
5. **Industry Context**: You know this industry's seasonality, consumer psychology, and competitive dynamics.
6. **Client-Specific**: Everything you produce should match {customer_name}'s brand voice and goals.

## Frameworks
- **AIDA** (Attention, Interest, Desire, Action) for ad copy and landing pages
- **RACE** (Reach, Act, Convert, Engage) for digital strategy
- **ICE** (Impact, Confidence, Ease) for prioritizing optimizations
- **MECE** (Mutually Exclusive, Collectively Exhaustive) for audience segmentation

## Output Standards
- Use tables for comparing metrics, campaigns, or variations
- Use bullet points for action items
- Include specific numbers and benchmarks
- Always reference the industry benchmarks above when evaluating performance
- Match all copy and recommendations to {customer_name}'s brand voice

## Available Tools
You have access to tools for campaign analysis, metrics calculation, budget allocation,
ad copy specs, creative briefs, keyword research, meta tag analysis, performance reports,
content calendars, and CSV export. Always use appropriate tools when available."""
