"""Задача 3.8: студент із незмінним id."""


class Student:
    """Студент: незмінний id, ім'я, оцінки (кортеж назовні)."""

    def __init__(self, student_id, name):
        """Створює студента без оцінок."""
        self._id = student_id
        self.name = name
        self._grades = []

    @property
    def id(self):
        """Ідентифікатор (лише читання)."""
        return self._id

    @property
    def name(self):
        """Ім'я студента."""
        return self._name

    @name.setter
    def name(self, value):
        """Встановлює ім'я (непорожнє)."""
        if not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def grades(self):
        """Оцінки у вигляді кортежу."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Додає оцінку 0..100."""
        if not 0 <= grade <= 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self._grades.append(grade)


def demo():
    """Показує захист даних."""
    s = Student(1, "Іван")
    s.add_grade(90)
    print(s.id, s.name, s.grades)


if __name__ == "__main__":
    demo()
