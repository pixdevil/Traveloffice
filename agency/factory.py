"""
AgencyFactory — Create and manage marketing employees for different customers.

This is the central hub of the agency. It:
- Creates new Employee instances configured per customer + industry
- Persists employee configs to disk so they survive restarts
- Manages the roster of all active employees
"""

import json
import os
import uuid
from pathlib import Path

from agency.employee import Employee
from agency.industries import get_industry, list_industries

DEFAULT_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "employees")


class AgencyFactory:
    """Create and manage marketing employees."""

    def __init__(self, data_dir: str = DEFAULT_DATA_DIR, api_key: str | None = None):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.api_key = api_key
        self._employees: dict[str, Employee] = {}

        # Load saved employees from disk
        self._load_all()

    def _load_all(self):
        """Load all saved employee configs from disk."""
        for config_file in self.data_dir.glob("*.json"):
            try:
                config = json.loads(config_file.read_text())
                industry = get_industry(config["industry"])
                employee = Employee(
                    employee_id=config["employee_id"],
                    customer=config["customer"],
                    industry=industry,
                    api_key=self.api_key,
                )
                self._employees[config["employee_id"]] = employee
            except Exception as e:
                print(f"Warning: Failed to load {config_file.name}: {e}")

    def _save_config(self, employee_id: str, customer: dict, industry_name: str):
        """Save an employee config to disk."""
        config = {
            "employee_id": employee_id,
            "customer": customer,
            "industry": industry_name,
        }
        config_path = self.data_dir / f"{employee_id}.json"
        config_path.write_text(json.dumps(config, indent=2))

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
            industry_name: Key from the industry registry (e.g. 'travel', 'ecommerce', 'saas')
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

        self._employees[employee_id] = employee
        self._save_config(employee_id, customer, industry_name)

        return employee

    def get_employee(self, employee_id: str) -> Employee:
        """Get an employee by ID. Raises KeyError if not found."""
        if employee_id not in self._employees:
            raise KeyError(f"Employee '{employee_id}' not found. Available: {list(self._employees.keys())}")
        return self._employees[employee_id]

    def list_employees(self) -> list[dict]:
        """List all employees with their summaries."""
        return [emp.summary for emp in self._employees.values()]

    def delete_employee(self, employee_id: str):
        """Delete an employee and its saved config."""
        if employee_id in self._employees:
            del self._employees[employee_id]
        config_path = self.data_dir / f"{employee_id}.json"
        if config_path.exists():
            config_path.unlink()

    @staticmethod
    def available_industries() -> list[str]:
        """List all available industry templates."""
        return list_industries()
