"""Задача 11.9 (S+O): розрахунок зарплати розділено на ролі."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from ch11_uml_solid.payroll_io import (
    MemoryEmployeeRepository, PayslipFormatter)


@dataclass
class Employee:
    """Працівник (лише дані)."""

    name: str
    position: str
    base: float


class SalaryStrategy(ABC):
    """Стратегія розрахунку зарплати для посади."""

    @abstractmethod
    def calc(self, base):
        """Повертає зарплату від базової ставки."""


class ManagerSalary(SalaryStrategy):
    """Менеджер: ставка × 1.5."""

    def calc(self, base):
        """Розрахунок для менеджера."""
        return base * 1.5


class DeveloperSalary(SalaryStrategy):
    """Розробник: ставка × 1.3."""

    def calc(self, base):
        """Розрахунок для розробника."""
        return base * 1.3


class InternSalary(SalaryStrategy):
    """Стажист: половина ставки."""

    def calc(self, base):
        """Розрахунок для стажиста."""
        return base * 0.5


class Payroll:
    """Оркеструє стратегії, репозиторій і форматувальник."""

    def __init__(self, strategies, repository, formatter):
        """Приймає словник «посада → стратегія» та залежності."""
        self._strategies = dict(strategies)
        self._repository = repository
        self._formatter = formatter

    def run(self, employee):
        """Рахує зарплату, зберігає працівника, повертає розрахунковий лист."""
        strategy = self._strategies.get(employee.position)
        if strategy is None:
            raise ValueError(f"Невідома посада: {employee.position}")
        salary = strategy.calc(employee.base)
        self._repository.save(employee)
        return self._formatter.format(employee, salary)


STRATEGIES = {"manager": ManagerSalary(), "developer": DeveloperSalary(),
              "intern": InternSalary()}


def demo():
    """Показує розрахунок для трьох посад."""
    payroll = Payroll(STRATEGIES, MemoryEmployeeRepository(),
                      PayslipFormatter())
    for position in STRATEGIES:
        print(payroll.run(Employee("Іван", position, 10000)))


if __name__ == "__main__":
    demo()
