"""
Generic marketing tools for the agency platform.

These tools are industry-agnostic — the industry context comes from the
Employee's system prompt, not from the tools themselves.
"""

from marketing_agent.tools.campaign import CAMPAIGN_TOOLS, CAMPAIGN_TOOL_HANDLERS
from marketing_agent.tools.copywriting import COPYWRITING_TOOLS, COPYWRITING_TOOL_HANDLERS
from marketing_agent.tools.seo import SEO_TOOLS, SEO_TOOL_HANDLERS
from marketing_agent.tools.reporting import REPORTING_TOOLS, REPORTING_TOOL_HANDLERS

ALL_TOOLS = CAMPAIGN_TOOLS + COPYWRITING_TOOLS + SEO_TOOLS + REPORTING_TOOLS

TOOL_HANDLERS = {
    **CAMPAIGN_TOOL_HANDLERS,
    **COPYWRITING_TOOL_HANDLERS,
    **SEO_TOOL_HANDLERS,
    **REPORTING_TOOL_HANDLERS,
}
