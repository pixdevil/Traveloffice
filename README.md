# Traveloffice — Performance Marketing Agent

AI-powered performance marketing agent for the travel industry, built with the Claude API.

## What It Does

This agent handles your full performance marketing stack:

- **Campaign Analysis** — Analyze campaign data, calculate KPIs (ROAS, CPA, CTR, LTV:CAC), identify top/underperformers
- **Ad Copy Generation** — Google Search ads, Meta ads, email copy with A/B variations
- **SEO & Keywords** — Keyword research, clustering, meta tag optimization
- **Budget Optimization** — Data-driven budget allocation across channels
- **Content Planning** — Social media calendars, blog content briefs
- **Reporting** — Performance reports with travel industry benchmarks

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your API key
export ANTHROPIC_API_KEY="your-key-here"

# 3. Run the agent (interactive mode)
python run.py

# 4. Or run a single task
python run.py --task "Generate Google Ads for summer vacation packages"

# 5. Analyze campaign data
python run.py --analyze templates/sample_campaign_data.csv
```

## Using with Claude Code

This repo includes a `CLAUDE.md` that configures Claude Code to act as your marketing agent. When you open this repo in Claude Code, it automatically has context about:

- Travel industry benchmarks and seasonality
- Channel-specific best practices (Google, Meta, Email, SEO)
- Marketing frameworks (AIDA, RACE, ICE)
- Your channel configuration and campaign templates

Just ask Claude Code any marketing question and it will respond as your performance marketing agent.

## Project Structure

```
marketing_agent/           # Core agent package
  agent.py                # Claude API integration with tool use
  prompts.py              # System prompts and prompt templates
  tools/
    campaign.py           # Campaign analysis & budget tools
    copywriting.py        # Ad copy specs & brief generation
    seo.py                # Keyword research & meta tag tools
    reporting.py          # Report generation & content calendars
config/
  channels.json           # Channel config with travel benchmarks
templates/
  sample_campaign_data.csv  # Sample data to test with
run.py                    # CLI entry point
CLAUDE.md                 # Claude Code agent configuration
```

## Available Tools

| Tool | What It Does |
|------|-------------|
| `analyze_campaign_data` | Parse CSV campaign data, compute metrics, find winners/losers |
| `calculate_marketing_metrics` | Compute CTR, CPC, CPA, ROAS, CVR, LTV:CAC from raw numbers |
| `recommend_budget_allocation` | Optimize spend across channels based on performance |
| `get_ad_specs` | Get character limits and best practices per channel |
| `generate_copy_brief` | Structured creative brief with A/B testing plan |
| `get_keyword_suggestions` | Travel keyword research with clustering |
| `analyze_meta_tags` | Score and optimize page titles and descriptions |
| `generate_performance_report` | Build report templates with industry benchmarks |
| `create_content_calendar` | Plan social/blog content with posting schedule |
| `export_report_csv` | Export any report data to CSV |

## Example Prompts

```
"Analyze my campaign data from campaigns.csv and tell me what to optimize"
"Generate 3 Google Search ad variations for luxury Maldives vacation packages"
"Create a 4-week Instagram content calendar for summer travel"
"What's the best budget split for $15k/month across Google, Meta, and Email?"
"Write a 5-email welcome sequence for new travel newsletter subscribers"
"Research SEO keywords for 'cheap flights to Europe'"
```
