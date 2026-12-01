"""Задача 5.3: працівники та фонд зарплат."""


class Employee:
    """Працівник із ставкою."""

    def __init__(self, name, rate):
        """Створює працівника; ставка не від'ємна."""
        if rate < 0:
            raise ValueError("Ставка не може бути від'ємною")
        self.name = name
        self.rate = rate

    def pay(self):
        """Виплата за місяць."""
        return self.rate


class Manager(Employee):
    """Менеджер: ставка плюс бонус."""

    def __init__(self, name, rate, bonus):
        """Створює менеджера."""
        super().__init__(name, rate)
        self.bonus = bonus

    def pay(self):
        """Ставка + бонус."""
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: ставка плюс надбавка за рівень."""

    LEVEL_BONUS = 1000

    def __init__(self, name, rate, level):
        """Створює розробника; рівень — 1 або більше."""
        super().__init__(name, rate)
        if level < 1:
            raise ValueError("Рівень починається з 1")
        self.level = level

    def pay(self):
        """Ставка + надбавка за кожен рівень."""
        return super().pay() + self.LEVEL_BONUS * self.level


def total_payroll(employees):
    """Загальна сума виплат усім працівникам зі списку."""
    return sum(e.pay() for e in employees)


def demo():
    """Показує фонд зарплат."""
    staff = [Employee("А", 10000), Manager("Б", 20000, 5000),
             Developer("В", 30000, 3)]
    print([e.pay() for e in staff], total_payroll(staff))


if __name__ == "__main__":
    demo()
