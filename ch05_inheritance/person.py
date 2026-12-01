"""Задача 5.6: Person → Student, Teacher."""


class Person:
    """Людина: прізвище та вік."""

    def __init__(self, surname, age):
        """Створює людину."""
        if age < 0:
            raise ValueError("Вік не може бути від'ємним")
        self.surname = surname
        self.age = age

    def info(self):
        """Базова інформація."""
        return f"{self.surname}, {self.age} р."


class Student(Person):
    """Студент: додає групу."""

    def __init__(self, surname, age, group):
        """Створює студента."""
        super().__init__(surname, age)
        self.group = group

    def info(self):
        """Базова інформація + група."""
        return f"{super().info()}, група {self.group}"


class Teacher(Person):
    """Викладач: додає кафедру."""

    def __init__(self, surname, age, department):
        """Створює викладача."""
        super().__init__(surname, age)
        self.department = department

    def info(self):
        """Базова інформація + кафедра."""
        return f"{super().info()}, кафедра {self.department}"


def students_only(people):
    """Повертає зі списку лише студентів (через isinstance)."""
    return [p for p in people if isinstance(p, Student)]


def demo():
    """Показує info() і фільтрацію."""
    people = [Student("Коваль", 19, "КН-21"), Teacher("Мельник", 45, "ІТ"),
              Person("Шевчук", 30)]
    for p in people:
        print(p.info())
    print([s.surname for s in students_only(people)])


if __name__ == "__main__":
    demo()
