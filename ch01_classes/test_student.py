"""Тести до задачі 1.5."""
import unittest

from ch01_classes.student import Student


class TestStudent(unittest.TestCase):
    """Тести класу Student."""

    def test_average_and_best(self):
        """Звичайний випадок."""
        s = Student("Коваль")
        s.add_grade(80)
        s.add_grade(100)
        self.assertEqual((s.average(), s.best()), (90, 100))

    def test_empty(self):
        """Граничний випадок: оцінок немає."""
        s = Student("Коваль")
        self.assertEqual((s.average(), s.best()), (0, None))
        self.assertFalse(s.has_debt())

    def test_debt_boundary(self):
        """Оцінка 60 — ще не борг, 59 — борг."""
        s = Student("Коваль")
        s.add_grade(60)
        self.assertFalse(s.has_debt())
        s.add_grade(59)
        self.assertTrue(s.has_debt())

    def test_invalid_grade(self):
        """Некоректна оцінка відхиляється."""
        with self.assertRaises(ValueError):
            Student("Коваль").add_grade(101)


if __name__ == "__main__":
    unittest.main()
