"""Задача 7.2: шаблонний метод побудови звіту."""
from abc import ABC, abstractmethod


class Report(ABC):
    """Звіт: build() задає каркас, нащадки — вміст."""

    def build(self):
        """Шаблонний метод: шапка + рядки + підвал."""
        lines = [self.header(), *self.rows(), self.footer()]
        return "\n".join(lines)

    @abstractmethod
    def header(self):
        """Шапка звіту."""

    @abstractmethod
    def rows(self):
        """Рядки звіту (список)."""

    def footer(self):
        """Підвал за замовчуванням."""
        return "--- кінець звіту ---"


class SalesReport(Report):
    """Звіт про продажі: товар → сума."""

    def __init__(self, sales):
        """Створює звіт зі словника продажів."""
        self.sales = dict(sales)

    def header(self):
        """Шапка продажів."""
        return "=== Продажі ==="

    def rows(self):
        """Рядок на кожен товар."""
        return [f"{name}: {amount}" for name, amount in self.sales.items()]

    def footer(self):
        """Підвал із загальною сумою."""
        return f"Разом: {sum(self.sales.values())}"


class InventoryReport(Report):
    """Звіт про склад (підвал — за замовчуванням)."""

    def __init__(self, items):
        """Створює звіт зі списку назв."""
        self.items = list(items)

    def header(self):
        """Шапка складу."""
        return "=== Склад ==="

    def rows(self):
        """Рядок на кожну позицію."""
        return [f"- {item}" for item in self.items]


def demo():
    """Показує два звіти."""
    print(SalesReport({"хліб": 30, "молоко": 50}).build())
    print(InventoryReport(["болти", "гайки"]).build())


if __name__ == "__main__":
    demo()
