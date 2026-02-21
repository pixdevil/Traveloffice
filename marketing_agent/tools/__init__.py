"""Marketing tools for the performance marketing agent."""

from marketing_agent.tools.campaign import CAMPAIGN_TOOLS
from marketing_agent.tools.copywriting import COPYWRITING_TOOLS
from marketing_agent.tools.seo import SEO_TOOLS
from marketing_agent.tools.reporting import REPORTING_TOOLS

ALL_TOOLS = CAMPAIGN_TOOLS + COPYWRITING_TOOLS + SEO_TOOLS + REPORTING_TOOLS
