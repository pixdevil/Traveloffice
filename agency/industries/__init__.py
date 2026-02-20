"""
Industry template system.

Each template is a dict that provides industry-specific context to an Employee agent:
- benchmarks, seasonality, audiences, competitors, terminology, and prompt fragments.

To add a new industry: create a new file in this package that defines an INDUSTRY dict
and register it in INDUSTRY_REGISTRY below.
"""

from agency.industries.travel import INDUSTRY as TRAVEL
from agency.industries.ecommerce import INDUSTRY as ECOMMERCE
from agency.industries.saas import INDUSTRY as SAAS
from agency.industries.real_estate import INDUSTRY as REAL_ESTATE
from agency.industries.health_wellness import INDUSTRY as HEALTH_WELLNESS

INDUSTRY_REGISTRY: dict[str, dict] = {
    "travel": TRAVEL,
    "ecommerce": ECOMMERCE,
    "saas": SAAS,
    "real_estate": REAL_ESTATE,
    "health_wellness": HEALTH_WELLNESS,
}


def get_industry(name: str) -> dict:
    """Get an industry template by name. Raises KeyError if not found."""
    key = name.lower().replace(" ", "_").replace("-", "_")
    if key not in INDUSTRY_REGISTRY:
        available = ", ".join(sorted(INDUSTRY_REGISTRY.keys()))
        raise KeyError(f"Unknown industry '{name}'. Available: {available}")
    return INDUSTRY_REGISTRY[key]


def list_industries() -> list[str]:
    """List all available industry templates."""
    return sorted(INDUSTRY_REGISTRY.keys())
