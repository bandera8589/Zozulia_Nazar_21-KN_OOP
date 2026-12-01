"""Збереження та форматування (задача 11.9)."""
from abc import ABC, abstractmethod


class EmployeeRepository(ABC):
    """Абстракція сховища працівників."""

    @abstractmethod
    def save(self, employee):
        """Зберігає працівника."""


class MemoryEmployeeRepository(EmployeeRepository):
    """Сховище в пам'яті."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.saved = []

    def save(self, employee):
        """Додає працівника до списку."""
        self.saved.append(employee)


class PayslipFormatter:
    """Формує розрахунковий лист."""

    def format(self, employee, salary):
        """Текст листа."""
        return f"{employee.name} ({employee.position}): {salary:.2f} грн"
