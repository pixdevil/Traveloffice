#!/usr/bin/env python3
"""CLI entry point for the Traveloffice Performance Marketing Agent."""

import argparse
import sys

from marketing_agent.agent import MarketingAgent


BANNER = """
╔══════════════════════════════════════════════════════════════╗
║          TRAVELOFFICE PERFORMANCE MARKETING AGENT           ║
║                    Powered by Claude                        ║
╠══════════════════════════════════════════════════════════════╣
║  Commands:                                                  ║
║    /help     — Show available commands                      ║
║    /reset    — Clear conversation history                   ║
║    /tools    — List available marketing tools               ║
║    /quit     — Exit the agent                               ║
║                                                             ║
║  Quick tasks:                                               ║
║    "Generate Google Ads for summer vacation packages"       ║
║    "Analyze my campaign performance" (provide CSV path)     ║
║    "Create a content calendar for Instagram"                ║
║    "Write email sequence for abandoned cart"                ║
║    "Research SEO keywords for beach hotels"                 ║
║    "Recommend budget allocation for $10k/month"             ║
╚══════════════════════════════════════════════════════════════╝
"""

HELP_TEXT = """
Available Commands:
  /help       Show this help message
  /reset      Clear conversation history and start fresh
  /tools      List all available marketing tools
  /quit       Exit the agent

Example Prompts:
  Campaign Analysis:
    "Analyze campaign data from campaigns.csv"
    "Calculate ROAS for $5000 spend, $18000 revenue, 200 conversions"
    "Recommend budget split for $15k across Google, Meta, and Email"

  Ad Copy:
    "Write Google Search ads for luxury Maldives packages"
    "Create Meta ad copy targeting family vacationers"
    "Generate 5 email subject lines for a flash sale"

  SEO:
    "Research keywords for 'cheap flights to Europe'"
    "Analyze meta tags for our landing page"
    "Create a content brief for 'best beach destinations 2026'"

  Reporting:
    "Generate a monthly performance report for February"
    "Create a 4-week Instagram content calendar"
    "Export campaign data to CSV"

  Strategy:
    "What's the best channel mix for a $20k/month budget?"
    "How should I structure my Google Ads account for travel?"
    "What A/B tests should I run this month?"
"""

TOOLS_TEXT = """
Available Marketing Tools:

  Campaign & Analytics:
    - analyze_campaign_data    — Analyze performance from CSV data
    - calculate_marketing_metrics — Compute CTR, CPC, ROAS, CPA, LTV:CAC
    - recommend_budget_allocation — Optimize spend across channels

  Ad Copy & Creative:
    - get_ad_specs             — Get channel specs and character limits
    - generate_copy_brief      — Create structured creative briefs

  SEO & Keywords:
    - get_keyword_suggestions  — Keyword research and clustering
    - analyze_meta_tags        — Score and optimize meta tags

  Reporting & Content:
    - generate_performance_report — Build performance report templates
    - create_content_calendar    — Plan social/blog content calendars
    - export_report_csv          — Export data to CSV files
"""


def run_interactive(agent: MarketingAgent):
    """Run the agent in interactive chat mode."""
    print(BANNER)

    while True:
        try:
            user_input = input("\n📊 You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye! Keep optimizing those campaigns.")
            break

        if not user_input:
            continue

        if user_input.lower() == "/quit":
            print("Goodbye! Keep optimizing those campaigns.")
            break
        elif user_input.lower() == "/help":
            print(HELP_TEXT)
            continue
        elif user_input.lower() == "/reset":
            agent.reset()
            print("Conversation history cleared. Starting fresh.")
            continue
        elif user_input.lower() == "/tools":
            print(TOOLS_TEXT)
            continue

        print("\n🤖 Agent: ", end="", flush=True)
        try:
            for chunk in agent.stream_chat(user_input):
                print(chunk, end="", flush=True)
            print()
        except Exception as e:
            print(f"\n[Error: {e}]")
            print("Make sure ANTHROPIC_API_KEY is set. See: export ANTHROPIC_API_KEY='your-key'")


def run_single_task(agent: MarketingAgent, task: str):
    """Run a single task and print the result."""
    print(f"Task: {task}\n")
    print("=" * 60)
    try:
        for chunk in agent.stream_chat(task):
            print(chunk, end="", flush=True)
        print()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure ANTHROPIC_API_KEY is set.")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Traveloffice Performance Marketing Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                                           # Interactive mode
  python run.py --task "Generate Google Ads for flights"  # Single task
  python run.py --analyze data/campaigns.csv              # Analyze CSV
        """,
    )
    parser.add_argument(
        "--task", "-t",
        type=str,
        help="Run a single marketing task and exit",
    )
    parser.add_argument(
        "--analyze", "-a",
        type=str,
        help="Path to campaign CSV file to analyze",
    )
    parser.add_argument(
        "--api-key",
        type=str,
        help="Anthropic API key (or set ANTHROPIC_API_KEY env var)",
    )

    args = parser.parse_args()
    agent = MarketingAgent(api_key=args.api_key)

    if args.analyze:
        run_single_task(
            agent,
            f"Analyze the campaign data in {args.analyze} and provide optimization recommendations.",
        )
    elif args.task:
        run_single_task(agent, args.task)
    else:
        run_interactive(agent)


if __name__ == "__main__":
    main()
