"""Задача 1.5: студент."""

DEBT_LIMIT = 60


class Student:
    """Студент із прізвищем і списком оцінок."""

    def __init__(self, surname):
        """Створює студента без оцінок."""
        self.surname = surname
        self.grades = []

    def add_grade(self, grade):
        """Додає оцінку (0..100)."""
        if not 0 <= grade <= 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self.grades.append(grade)

    def average(self):
        """Повертає середню оцінку (0, якщо оцінок немає)."""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def best(self):
        """Повертає найкращу оцінку (None, якщо оцінок немає)."""
        return max(self.grades, default=None)

    def has_debt(self):
        """Повертає True, якщо є оцінка нижче 60."""
        return any(g < DEBT_LIMIT for g in self.grades)


def demo():
    """Показує незалежність двох студентів."""
    a, b = Student("Коваль"), Student("Мельник")
    a.add_grade(90)
    a.add_grade(55)
    print(a.surname, a.average(), a.best(), a.has_debt())
    print(b.surname, b.average(), b.best(), b.has_debt())


if __name__ == "__main__":
    demo()
