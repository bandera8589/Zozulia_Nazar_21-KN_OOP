"""Розширення задачі 11.5: нова знижка в окремому файлі,
без змін pricing.py."""
from ch11_uml_solid.pricing import Discount


class EmployeeDiscount(Discount):
    """Працівник компанії: 30 %."""

    def apply(self, amount):
        """Мінус 30 %."""
        return amount * 0.7
