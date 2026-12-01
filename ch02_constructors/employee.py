"""Задача 2.1: працівник із лічильником об'єктів."""

DEFAULT_SALARY = 10000


class Employee:
    """Працівник: ім'я та зарплата; клас рахує створені об'єкти."""

    count = 0

    def __init__(self, name, salary=DEFAULT_SALARY):
        """Створює працівника й збільшує лічильник класу."""
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self.name = name
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent):
        """Підвищує зарплату на percent відсотків."""
        if percent < 0:
            raise ValueError("Відсоток не може бути від'ємним")
        self.salary *= 1 + percent / 100


def demo():
    """Створює трьох працівників."""
    a, b, c = Employee("Іван"), Employee("Ольга", 20000), Employee("Петро")
    b.raise_salary(10)
    print(a.salary, b.salary, c.salary, "Створено:", Employee.count)


if __name__ == "__main__":
    demo()
