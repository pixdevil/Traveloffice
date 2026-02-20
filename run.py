#!/usr/bin/env python3
"""CLI entry point for the AI Growth Agency platform."""

import argparse
import json
import sys

from agency.factory import AgencyFactory
from agency.employee import Employee


BANNER = """
╔══════════════════════════════════════════════════════════════╗
║              AI GROWTH AGENCY — Marketing Platform           ║
║                      Powered by Claude                       ║
╠══════════════════════════════════════════════════════════════╣
║  Agency Commands:                                            ║
║    /employees   — List all marketing employees               ║
║    /hire        — Create a new employee for a customer       ║
║    /switch <id> — Switch to a different employee             ║
║    /fire <id>   — Remove an employee                         ║
║    /industries  — List available industry templates          ║
║    /info        — Show current employee's profile            ║
║                                                              ║
║  Marketing Commands:                                         ║
║    /tools       — List available marketing tools             ║
║    /reset       — Clear conversation history                 ║
║    /help        — Show all commands                          ║
║    /quit        — Exit                                       ║
╚══════════════════════════════════════════════════════════════╝
"""

HELP_TEXT = """
Agency Management:
  /hire           Interactive wizard to create a new marketing employee
  /employees      List all active employees with their customer info
  /switch <id>    Switch to a different employee by ID
  /fire <id>      Delete an employee
  /industries     Show all available industry templates
  /info           Show current employee's customer profile and industry

Marketing Work (with active employee):
  /tools          List available marketing tools
  /reset          Clear conversation history
  /help           Show this help message
  /quit           Exit the agency

Example Prompts (once an employee is active):
  "Generate Google Ads for our summer sale"
  "Analyze campaign data from campaigns.csv"
  "Create a 4-week Instagram content calendar"
  "Research SEO keywords for our main product"
  "Recommend budget allocation for $15k/month"
  "Write a 5-email welcome sequence for new subscribers"
"""

TOOLS_TEXT = """
Available Marketing Tools:

  Campaign & Analytics:
    - analyze_campaign_data      — Analyze performance from CSV data
    - calculate_marketing_metrics — Compute CTR, CPC, ROAS, CPA, LTV:CAC
    - recommend_budget_allocation — Optimize spend across channels

  Ad Copy & Creative:
    - get_ad_specs               — Get channel specs and character limits
    - generate_copy_brief        — Create structured creative briefs

  SEO & Keywords:
    - get_keyword_suggestions    — Keyword research and clustering
    - analyze_meta_tags          — Score and optimize meta tags

  Reporting & Content:
    - generate_performance_report — Build performance report templates
    - create_content_calendar     — Plan social/blog content calendars
    - export_report_csv           — Export data to CSV files
"""


def prompt_input(label: str, default: str = "") -> str:
    """Prompt user for input with an optional default."""
    suffix = f" [{default}]" if default else ""
    value = input(f"  {label}{suffix}: ").strip()
    return value if value else default


def hire_wizard(factory: AgencyFactory) -> Employee | None:
    """Interactive wizard to create a new marketing employee."""
    print("\n--- Hire a New Marketing Employee ---\n")

    # Industry selection
    industries = factory.available_industries()
    print("  Available industries:")
    for i, ind in enumerate(industries, 1):
        print(f"    {i}. {ind}")
    print(f"    {len(industries) + 1}. [Custom — describe your own]")

    choice = prompt_input("Select industry (number)")
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(industries):
            industry_name = industries[idx]
        else:
            industry_name = prompt_input("Custom industry name")
            print(f"\n  Note: '{industry_name}' is not a built-in template.")
            print("  The employee will use generic marketing knowledge.")
            print("  To add a custom template, create a file in agency/industries/\n")
            industry_name = "ecommerce"  # fallback to generic
    except ValueError:
        industry_name = choice if choice in industries else "ecommerce"

    print(f"\n  Industry: {industry_name}\n")

    # Customer profile
    name = prompt_input("Company/brand name")
    if not name:
        print("  Name is required.")
        return None

    products_raw = prompt_input("Products/services (comma-separated)")
    products = [p.strip() for p in products_raw.split(",") if p.strip()] or ["General products"]

    audience = prompt_input("Target audience", "General consumers")
    voice = prompt_input("Brand voice/tone", "Professional and engaging")
    website = prompt_input("Website URL (optional)", "")

    goals_raw = prompt_input("Marketing goals (comma-separated)", "Drive revenue, Increase ROAS")
    goals = [g.strip() for g in goals_raw.split(",") if g.strip()]

    budget_raw = prompt_input("Monthly marketing budget ($)", "5000")
    try:
        budget = float(budget_raw.replace(",", "").replace("$", ""))
    except ValueError:
        budget = 5000.0

    channels_raw = prompt_input("Active channels (comma-separated)", "Google Ads, Meta Ads, Email")
    channels = [c.strip() for c in channels_raw.split(",") if c.strip()]

    customer = {
        "name": name,
        "products": products,
        "audience": audience,
        "voice": voice,
        "goals": goals,
        "budget": budget,
        "channels": channels,
        "website": website,
    }

    print(f"\n  Creating employee for {name} ({industry_name})...")
    employee = factory.create_employee(customer=customer, industry_name=industry_name)
    print(f"  Employee created: {employee.employee_id}")
    print(f"  Name: {employee.display_name}\n")

    return employee


def show_employees(factory: AgencyFactory):
    """Display all active employees."""
    employees = factory.list_employees()
    if not employees:
        print("\n  No employees yet. Use /hire to create one.\n")
        return

    print(f"\n  Active Employees ({len(employees)}):")
    print("  " + "-" * 56)
    for emp in employees:
        budget_str = f"${emp['budget']:,.0f}/mo" if emp.get("budget") else "N/A"
        print(f"  ID: {emp['employee_id']}")
        print(f"    Customer: {emp['customer']} | Industry: {emp['industry']}")
        print(f"    Budget: {budget_str} | Channels: {', '.join(emp.get('channels', []))}")
        print(f"    Goals: {', '.join(emp.get('goals', []))}")
        print()


def show_info(employee: Employee):
    """Show current employee's profile."""
    s = employee.summary
    print(f"\n  Current Employee: {employee.display_name}")
    print(f"  ID: {s['employee_id']}")
    print(f"  Industry: {s['industry']}")
    print(f"  Budget: ${s.get('budget', 0):,.0f}/mo")
    print(f"  Channels: {', '.join(s.get('channels', []))}")
    print(f"  Goals: {', '.join(s.get('goals', []))}")
    print()


def run_interactive(factory: AgencyFactory, initial_employee: Employee | None = None):
    """Run the agency in interactive mode."""
    print(BANNER)

    employee = initial_employee

    if not employee:
        employees = factory.list_employees()
        if employees:
            print(f"  Found {len(employees)} existing employee(s). Use /employees to list, /switch <id> to select.\n")
        else:
            print("  No employees yet. Use /hire to create your first marketing employee.\n")

    while True:
        if employee:
            prompt_label = f"\n[{employee.customer['name']}] You: "
        else:
            prompt_label = "\n[No employee] You: "

        try:
            user_input = input(prompt_label).strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break

        if not user_input:
            continue

        lower = user_input.lower()

        # Agency commands
        if lower == "/quit":
            print("Goodbye!")
            break
        elif lower == "/help":
            print(HELP_TEXT)
            continue
        elif lower == "/tools":
            print(TOOLS_TEXT)
            continue
        elif lower == "/employees":
            show_employees(factory)
            continue
        elif lower == "/industries":
            print("\n  Available industry templates:")
            for ind in factory.available_industries():
                print(f"    - {ind}")
            print("\n  To add a new industry, create a template in agency/industries/\n")
            continue
        elif lower == "/hire":
            new_emp = hire_wizard(factory)
            if new_emp:
                employee = new_emp
                print(f"  Switched to: {employee.display_name}")
            continue
        elif lower.startswith("/switch"):
            parts = user_input.split(maxsplit=1)
            if len(parts) < 2:
                print("  Usage: /switch <employee_id>")
                show_employees(factory)
                continue
            try:
                employee = factory.get_employee(parts[1].strip())
                employee.reset()
                print(f"  Switched to: {employee.display_name}")
            except KeyError as e:
                print(f"  {e}")
            continue
        elif lower.startswith("/fire"):
            parts = user_input.split(maxsplit=1)
            if len(parts) < 2:
                print("  Usage: /fire <employee_id>")
                continue
            eid = parts[1].strip()
            factory.delete_employee(eid)
            print(f"  Employee {eid} removed.")
            if employee and employee.employee_id == eid:
                employee = None
                print("  No active employee. Use /hire or /switch.")
            continue
        elif lower == "/info":
            if employee:
                show_info(employee)
            else:
                print("  No active employee. Use /hire first.")
            continue
        elif lower == "/reset":
            if employee:
                employee.reset()
                print("  Conversation history cleared.")
            else:
                print("  No active employee.")
            continue

        # Marketing work — needs an active employee
        if not employee:
            print("  No active employee. Use /hire to create one or /switch to select one.")
            continue

        print(f"\n  [{employee.customer['name']} Agent]: ", end="", flush=True)
        try:
            for chunk in employee.stream_chat(user_input):
                print(chunk, end="", flush=True)
            print()
        except Exception as e:
            print(f"\n  [Error: {e}]")
            print("  Make sure ANTHROPIC_API_KEY is set: export ANTHROPIC_API_KEY='your-key'")


def run_single_task(factory: AgencyFactory, employee_id: str, task: str):
    """Run a single task with a specific employee."""
    try:
        employee = factory.get_employee(employee_id)
    except KeyError as e:
        print(f"Error: {e}")
        sys.exit(1)

    print(f"Employee: {employee.display_name}")
    print(f"Task: {task}\n")
    print("=" * 60)
    try:
        for chunk in employee.stream_chat(task):
            print(chunk, end="", flush=True)
        print()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def quick_hire(factory: AgencyFactory, config_path: str) -> Employee:
    """Create an employee from a JSON config file."""
    with open(config_path) as f:
        config = json.load(f)

    return factory.create_employee(
        customer=config["customer"],
        industry_name=config["industry"],
        employee_id=config.get("employee_id"),
    )


def main():
    parser = argparse.ArgumentParser(
        description="AI Growth Agency — Marketing Platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                                                  # Interactive mode
  python run.py --hire config/customer.json                      # Create employee from config
  python run.py --employee acme-abc123 --task "Generate ads"     # Run task with employee
  python run.py --list                                           # List all employees
        """,
    )
    parser.add_argument("--task", "-t", type=str, help="Run a single task")
    parser.add_argument("--employee", "-e", type=str, help="Employee ID to use")
    parser.add_argument("--hire", type=str, help="Path to customer JSON config to hire from")
    parser.add_argument("--list", "-l", action="store_true", help="List all employees")
    parser.add_argument("--api-key", type=str, help="Anthropic API key")

    args = parser.parse_args()
    factory = AgencyFactory(api_key=args.api_key)

    if args.list:
        show_employees(factory)
        return

    initial_employee = None

    if args.hire:
        initial_employee = quick_hire(factory, args.hire)
        print(f"Hired: {initial_employee.display_name} ({initial_employee.employee_id})")

    if args.task:
        eid = args.employee or (initial_employee.employee_id if initial_employee else None)
        if not eid:
            print("Error: --task requires --employee <id> or --hire <config>")
            sys.exit(1)
        run_single_task(factory, eid, args.task)
    else:
        if args.employee:
            try:
                initial_employee = factory.get_employee(args.employee)
            except KeyError as e:
                print(f"Error: {e}")
                sys.exit(1)
        run_interactive(factory, initial_employee)


if __name__ == "__main__":
    main()
