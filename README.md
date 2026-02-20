# AI Growth Agency

A generic AI-powered growth agency platform that creates industry-specific marketing employees for any customer. Each employee is a Claude-powered agent configured with the customer's brand, industry benchmarks, and the full performance marketing toolkit.

**Think of it as:** You run an agency. Each customer gets a dedicated AI marketing employee who knows their brand, their industry, and has access to all the tools.

## Quick Start

```bash
# 1. Install
pip install -r requirements.txt

# 2. Set your API key
export ANTHROPIC_API_KEY="your-key-here"

# 3. Launch the agency
python run.py
```

Then use `/hire` to create your first marketing employee:

```
[No employee] You: /hire

--- Hire a New Marketing Employee ---

  Available industries:
    1. ecommerce
    2. health_wellness
    3. real_estate
    4. saas
    5. travel

  Select industry (number): 1
  Company/brand name: GlowSkin
  Products/services: Natural skincare, serums, moisturizers
  Target audience: Women 25-45 interested in clean beauty
  Brand voice: Warm, science-backed, empowering
  Marketing goals: Increase ROAS, grow DTC sales, build email list
  Monthly marketing budget ($): 8000
  Active channels: Google Ads, Meta Ads, Email, Instagram

  Employee created: glowskin-a3f21b

[GlowSkin] You: Generate Meta ad copy for our new vitamin C serum launch
```

## How It Works

```
You (Agency Owner)
  |
  |-- /hire --> Create Employee for Customer A (Travel industry)
  |-- /hire --> Create Employee for Customer B (E-commerce)
  |-- /hire --> Create Employee for Customer C (SaaS)
  |
  +-- Each employee knows:
       |-- Customer's brand, products, voice, goals, budget
       |-- Industry benchmarks, seasonality, competitors
       +-- Has access to 10 marketing tools
```

## Supported Industries

| Industry | Key Focus |
|----------|-----------|
| **Travel & Hospitality** | Flights, hotels, packages. Seasonal peaks, destination marketing |
| **E-commerce / DTC** | Online retail, BFCM, product launches, AOV optimization |
| **SaaS / B2B** | Free trials, demos, pipeline, CAC payback, MRR growth |
| **Real Estate** | Listings, leads, showings, seasonal buying cycles |
| **Health & Wellness** | Subscriptions, compliance-aware copy, transformation messaging |

Adding a new industry is one file — see `agency/industries/` for examples.

## CLI Commands

| Command | What it does |
|---------|-------------|
| `/hire` | Interactive wizard to create a new marketing employee |
| `/employees` | List all active employees |
| `/switch <id>` | Switch to a different employee |
| `/fire <id>` | Remove an employee |
| `/industries` | List available industry templates |
| `/info` | Show current employee's customer profile |
| `/tools` | List marketing tools |
| `/reset` | Clear conversation history |

## Programmatic Usage

```python
from agency.factory import AgencyFactory

factory = AgencyFactory()

# Create employees for different customers
travel_emp = factory.create_employee(
    customer={
        "name": "SunChaser Travel",
        "products": ["Flights", "Hotels", "Packages"],
        "audience": "Millennial travelers",
        "voice": "Adventurous and friendly",
        "goals": ["5x ROAS", "Grow bookings 30%"],
        "budget": 15000,
        "channels": ["Google Ads", "Meta Ads", "Email"],
    },
    industry_name="travel",
)

saas_emp = factory.create_employee(
    customer={
        "name": "FlowMetrics",
        "products": ["Analytics dashboard", "Reporting API"],
        "audience": "Marketing managers at mid-market companies",
        "voice": "Data-driven and clear",
        "goals": ["200 demos/month", "CAC under $150"],
        "budget": 25000,
        "channels": ["Google Search", "LinkedIn", "Email"],
    },
    industry_name="saas",
)

# Each employee has full context about their customer + industry
print(travel_emp.chat("Generate Google Ads for summer vacation packages"))
print(saas_emp.chat("Write LinkedIn ad copy for our analytics platform"))
```

## Hire from Config File

```bash
# Create from a JSON config
python run.py --hire templates/sample_customer.json

# Run a task with a specific employee
python run.py --employee sunchaser-travel-a3f21b --task "Generate ads for summer"

# List all employees
python run.py --list
```

Sample configs are in `templates/`.

## Marketing Tools (Available to All Employees)

| Tool | Description |
|------|-------------|
| `analyze_campaign_data` | Parse CSV data, compute metrics, find winners/losers |
| `calculate_marketing_metrics` | CTR, CPC, CPA, ROAS, CVR, LTV:CAC from raw numbers |
| `recommend_budget_allocation` | Optimize spend across channels based on performance |
| `get_ad_specs` | Character limits and best practices per ad channel |
| `generate_copy_brief` | Structured creative briefs with A/B testing plans |
| `get_keyword_suggestions` | Keyword research with clustering |
| `analyze_meta_tags` | Score and optimize page titles/descriptions |
| `generate_performance_report` | Reports with industry-specific benchmarks |
| `create_content_calendar` | Social media and blog content planning |
| `export_report_csv` | Export any report data to CSV |

## Project Structure

```
agency/                    # Core platform
  factory.py              # Creates and manages employees
  employee.py             # Configurable per-customer agent
  prompts.py              # Dynamic prompt builder
  industries/             # Pluggable industry templates
    travel.py
    ecommerce.py
    saas.py
    real_estate.py
    health_wellness.py
marketing_agent/           # Shared marketing tools
  tools/
    campaign.py           # Campaign analysis
    copywriting.py        # Ad copy generation
    seo.py                # SEO and keywords
    reporting.py          # Reports and calendars
run.py                    # CLI entry point
```

## Adding a New Industry

Create `agency/industries/your_industry.py`:

```python
INDUSTRY = {
    "name": "Your Industry",
    "slug": "your_industry",
    "description": "...",
    "seasonality": {"peak": [...], "off_peak": [...]},
    "benchmarks": {"google_search": {"ctr": ..., "cpc": ..., "cvr": ..., "roas": ...}},
    "audiences": ["Segment 1", "Segment 2"],
    "competitors": ["Competitor A", "Competitor B"],
    "keywords_seed": ["keyword 1", "keyword 2"],
    "emotional_triggers": ["trigger 1", "trigger 2"],
    "copy_rules": ["Rule 1", "Rule 2"],
    "kpi_priorities": ["KPI 1", "KPI 2"],
}
```

Then register it in `agency/industries/__init__.py`.
