"""Задача 12.2: Creator."""


class Enrollment:
    """Запис студента на курс."""

    def __init__(self, student):
        """Створює запис."""
        self.student = student


class Course:
    """Курс.

    GRASP — Creator: курс містить записи (Enrollment), веде їх облік
    і має всі дані для створення, тому створює їх у enroll() сам.
    """

    def __init__(self, title, capacity):
        """Створює курс із додатною місткістю."""
        if capacity <= 0:
            raise ValueError("Місткість має бути додатною")
        self.title = title
        self.capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записує студента; дублікат і переповнення — ValueError."""
        if student in self.students():
            raise ValueError(f"{student} уже записаний")
        if len(self._enrollments) >= self.capacity:
            raise ValueError("Курс заповнений")
        self._enrollments.append(Enrollment(student))

    def students(self):
        """Записані студенти у вигляді кортежу."""
        return tuple(e.student for e in self._enrollments)


def demo():
    """Показує запис на курс."""
    course = Course("ООП", 2)
    course.enroll("Іван")
    course.enroll("Олена")
    print(course.students())


if __name__ == "__main__":
    demo()
