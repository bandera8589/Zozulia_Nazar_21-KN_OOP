"""Задача 8.4: агрегація «багато до багатьох» — працівники й команди."""


class Employee:
    """Працівник може входити до кількох команд."""

    def __init__(self, name, salary):
        """Створює працівника."""
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self.name = name
        self.salary = salary
        self._teams = []

    @property
    def teams(self):
        """Команди працівника (копія списку)."""
        return list(self._teams)

    def _join(self, team):
        """Службовий метод: запам'ятовує команду (викликає Team)."""
        self._teams.append(team)

    def _leave(self, team):
        """Службовий метод: забуває команду (викликає Team)."""
        self._teams.remove(team)


class Team:
    """Команда. Зв'язок із Employee — агрегація: працівники існують
    незалежно від команди."""

    def __init__(self, name):
        """Створює порожню команду."""
        self.name = name
        self._members = []

    @property
    def members(self):
        """Учасники (копія списку)."""
        return list(self._members)

    def add_member(self, employee):
        """Додає працівника; підтримує обидва боки зв'язку."""
        if employee in self._members:
            raise ValueError("Працівник уже в команді")
        self._members.append(employee)
        employee._join(self)

    def remove_member(self, employee):
        """Видаляє працівника з обох боків зв'язку."""
        if employee not in self._members:
            raise ValueError("Працівника немає в команді")
        self._members.remove(employee)
        employee._leave(self)

    def total_salary(self):
        """Сумарна зарплата команди."""
        return sum(e.salary for e in self._members)


def demo():
    """Показує працівника в двох командах."""
    ivan = Employee("Іван", 30000)
    a, b = Team("Backend"), Team("QA")
    a.add_member(ivan)
    b.add_member(ivan)
    print([t.name for t in ivan.teams], a.total_salary())


if __name__ == "__main__":
    demo()
