"""Тести до задачі 3.8."""
import unittest

from ch03_encapsulation.student import Student


class TestStudent(unittest.TestCase):
    """Тести класу Student."""

    def test_add_grade(self):
        """Додавання лише через add_grade."""
        s = Student(1, "A")
        s.add_grade(90)
        s.add_grade(75)
        self.assertEqual(s.grades, (90, 75))

    def test_grades_immutable(self):
        """Кортеж оцінок змінити ззовні не можна."""
        s = Student(1, "A")
        s.add_grade(90)
        self.assertIsInstance(s.grades, tuple)
        with self.assertRaises(TypeError):
            s.grades[0] = 1

    def test_id_read_only(self):
        """id змінити не можна."""
        with self.assertRaises(AttributeError):
            Student(1, "A").id = 2

    def test_invalid(self):
        """Некоректні дані відхиляються."""
        with self.assertRaises(ValueError):
            Student(1, "A").add_grade(101)
        with self.assertRaises(ValueError):
            Student(1, "  ")


if __name__ == "__main__":
    unittest.main()
