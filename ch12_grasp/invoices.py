"""Задача 12.7: Pure Fabrication."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    """Рахунок: лише дані, зберігати себе не вміє."""

    number: int
    amount: float


class InvoiceRepository:
    """GRASP — Pure Fabrication: штучний клас, якого немає в предметній
    області; він бере на себе збереження, щоб Invoice лишався простим."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._invoices = {}

    def save(self, invoice):
        """Зберігає рахунок; той самий номер замінює запис."""
        self._invoices[invoice.number] = invoice

    def find(self, number):
        """Повертає рахунок або None."""
        return self._invoices.get(number)

    def total_amount(self):
        """Сума всіх збережених рахунків."""
        return sum(i.amount for i in self._invoices.values())


def demo():
    """Показує збереження й заміну."""
    repo = InvoiceRepository()
    repo.save(Invoice(1, 100))
    repo.save(Invoice(1, 150))
    repo.save(Invoice(2, 50))
    print(repo.find(1), repo.find(9), repo.total_amount())


if __name__ == "__main__":
    demo()
