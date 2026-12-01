"""Тести до задачі 5.8."""
import unittest

from ch05_inheritance.mixins import Book, Point


class TestMixins(unittest.TestCase):
    """Тести міксинів."""

    def test_repr(self):
        """Автоматичний repr для обох класів."""
        self.assertEqual(repr(Point(1, 2)), "Point(x=1, y=2)")
        self.assertEqual(repr(Book("A", "B", 1)),
                         "Book(title='A', author='B', year=1)")

    def test_eq(self):
        """Рівність і нерівність за атрибутами."""
        self.assertEqual(Point(1, 2), Point(1, 2))
        self.assertNotEqual(Point(1, 2), Point(1, 3))
        self.assertEqual(Book("A", "B", 1), Book("A", "B", 1))

    def test_different_types_not_equal(self):
        """Об'єкти різних типів не рівні, навіть з однаковими полями."""
        self.assertNotEqual(Point(1, 2), (1, 2))
        self.assertNotEqual(Point(1, 2), Book(1, 2, 3))

    def test_mixins_are_reusable(self):
        """Обидва класи отримали методи від міксинів."""
        self.assertNotIn("__repr__", vars(Point))
        self.assertNotIn("__eq__", vars(Book))


if __name__ == "__main__":
    unittest.main()
