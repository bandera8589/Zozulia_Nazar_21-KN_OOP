"""Задача 10.9: робота зі списками dataclass-об'єктів."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Employee:
    """Працівник."""

    name: str
    dept: str
    salary: float


def sort_employees(items):
    """Сортує за відділом, а в межах відділу — за зарплатою спаданням."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items, key):
    """Групує елементи за значенням функції key."""
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def top_n(items, n):
    """n працівників із найбільшою зарплатою."""
    return sorted(items, key=lambda e: e.salary, reverse=True)[:n]


def dept_totals(items):
    """Сумарна зарплата по відділах."""
    totals = defaultdict(float)
    for e in items:
        totals[e.dept] += e.salary
    return dict(totals)


def demo():
    """Показує обробку списку працівників."""
    staff = [Employee("А", "IT", 100), Employee("Б", "HR", 70),
             Employee("В", "IT", 120)]
    print([e.name for e in sort_employees(staff)], dept_totals(staff))
    groups = group_by(staff, lambda e: e.dept)
    print([e.name for e in top_n(staff, 2)], list(groups))


if __name__ == "__main__":
    demo()
