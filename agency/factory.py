"""
AgencyFactory — Create and manage marketing employees for different customers.

This is the central hub of the agency. It:
- Creates new Employee instances configured per customer + industry
- Persists employee configs via the EmployeeRegistry
- Manages the roster of all active employees
"""

import uuid

from agency.employee import Employee
from agency.registry import EmployeeRegistry
from agency.industries import get_industry, list_industries


class AgencyFactory:
    """Create and manage marketing employees."""

    def __init__(self, api_key: str | None = None, registry_path: str | None = None):
        self.api_key = api_key
        if registry_path:
            self.registry = EmployeeRegistry(path=registry_path)
        else:
            self.registry = EmployeeRegistry()

        # Cache of live Employee instances
        self._live: dict[str, Employee] = {}

    def create_employee(
        self,
        customer: dict,
        industry_name: str,
        employee_id: str | None = None,
    ) -> Employee:
        """
        Create a new marketing employee for a customer.

        Args:
            customer: Customer profile dict. Required keys:
                - name (str): Brand/company name
                - products (list[str]): What they sell
                - audience (str): Target audience
                - voice (str): Brand tone
                - goals (list[str]): Marketing goals
                - budget (float): Monthly budget
                - channels (list[str]): Marketing channels
            industry_name: Key from the industry registry
                (e.g. 'travel', 'ecommerce', 'saas', 'real_estate', 'health_wellness')
            employee_id: Optional custom ID. Auto-generated if not provided.

        Returns:
            Configured Employee instance ready for use.
        """
        industry = get_industry(industry_name)

        if employee_id is None:
            slug = customer["name"].lower().replace(" ", "-")[:20]
            employee_id = f"{slug}-{uuid.uuid4().hex[:6]}"

        employee = Employee(
            employee_id=employee_id,
            customer=customer,
            industry=industry,
            api_key=self.api_key,
        )

        # Persist config
        self.registry.add(employee_id, {
            "industry": industry_name,
            "customer": customer,
        })

        self._live[employee_id] = employee
        return employee

    def get_employee(self, employee_id: str) -> Employee:
        """Get a live employee instance, rehydrating from registry if needed.

        Raises KeyError if the employee is not found.
        """
        if employee_id in self._live:
            return self._live[employee_id]

        config = self.registry.get(employee_id)
        if config is None:
            available = [e["employee_id"] for e in self.registry.list_all()]
            raise KeyError(
                f"Employee '{employee_id}' not found. "
                f"Available: {available}"
            )

        industry = get_industry(config["industry"])
        employee = Employee(
            employee_id=employee_id,
            customer=config["customer"],
            industry=industry,
            api_key=self.api_key,
        )
        self._live[employee_id] = employee
        return employee

    def delete_employee(self, employee_id: str):
        """Remove an employee from the registry and live cache."""
        self._live.pop(employee_id, None)
        self.registry.remove(employee_id)

    def list_employees(self) -> list[dict]:
        """List all employees with their summaries."""
        results = []
        for entry in self.registry.list_all():
            customer = entry.get("customer", {})
            results.append({
                "employee_id": entry["employee_id"],
                "customer": customer.get("name", "Unknown"),
                "industry": entry.get("industry", "Unknown"),
                "channels": customer.get("channels", []),
                "budget": customer.get("budget"),
                "goals": customer.get("goals", []),
            })
        return results

    @staticmethod
    def available_industries() -> list[str]:
        """List all available industry templates."""
        return list_industries()
