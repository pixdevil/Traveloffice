"""
Employee Registry — Persistent store of all created employees.

Saves/loads employee configs as JSON so they survive restarts.
"""

import json
import os
from pathlib import Path

DEFAULT_REGISTRY_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "data", "employees.json"
)


class EmployeeRegistry:
    """Manages the collection of employee configurations."""

    def __init__(self, path: str = DEFAULT_REGISTRY_PATH):
        self.path = path
        self._employees: dict[str, dict] = {}
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                self._employees = json.load(f)

    def _save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as f:
            json.dump(self._employees, f, indent=2)

    def add(self, employee_id: str, config: dict):
        """Register a new employee."""
        self._employees[employee_id] = config
        self._save()

    def get(self, employee_id: str) -> dict | None:
        """Get an employee config by ID."""
        return self._employees.get(employee_id)

    def remove(self, employee_id: str) -> bool:
        """Remove an employee. Returns True if found and removed."""
        if employee_id in self._employees:
            del self._employees[employee_id]
            self._save()
            return True
        return False

    def list_all(self) -> list[dict]:
        """List all employees with their configs."""
        results = []
        for eid, config in self._employees.items():
            results.append({"employee_id": eid, **config})
        return results

    def count(self) -> int:
        return len(self._employees)
