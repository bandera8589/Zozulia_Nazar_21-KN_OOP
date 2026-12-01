"""Тести до задачі 5.6."""
import unittest

from ch05_inheritance.person import Person, Student, Teacher, students_only


class TestPerson(unittest.TestCase):
    """Тести ієрархії Person."""

    def test_info_extends_base(self):
        """info() нащадків розширює базовий."""
        self.assertEqual(Person("A", 30).info(), "A, 30 р.")
        self.assertEqual(Student("A", 19, "КН").info(), "A, 19 р., група КН")
        self.assertEqual(Teacher("A", 40, "ІТ").info(),
                         "A, 40 р., кафедра ІТ")

    def test_students_only(self):
        """Фільтр повертає лише студентів."""
        s = Student("A", 19, "КН")
        people = [Person("B", 30), s, Teacher("C", 40, "ІТ")]
        self.assertEqual(students_only(people), [s])

    def test_students_only_empty(self):
        """Граничні випадки: порожній список і відсутність студентів."""
        self.assertEqual(students_only([]), [])
        self.assertEqual(students_only([Person("A", 1)]), [])

    def test_invalid_age(self):
        """Від'ємний вік відхиляється."""
        with self.assertRaises(ValueError):
            Student("A", -1, "КН")


if __name__ == "__main__":
    unittest.main()
