"""Тести до задачі 1.10."""
import unittest

from ch01_classes.book import Book
from ch01_classes.library import Library


class TestLibrary(unittest.TestCase):
    """Тести класу Library."""

    def setUp(self):
        """Готує бібліотеку з трьома книгами."""
        self.lib = Library()
        self.lib.add(Book("A", "X", 100))
        self.lib.add(Book("B", "X", 300))
        self.lib.add(Book("C", "Y", 50))

    def test_find(self):
        """Пошук за автором."""
        self.assertEqual([b.title for b in self.lib.find("X")], ["A", "B"])
        self.assertEqual(self.lib.find("Z"), [])

    def test_total_and_longest(self):
        """Сума сторінок і найдовша книга."""
        self.assertEqual(self.lib.total_pages(), 450)
        self.assertEqual(self.lib.longest().title, "B")

    def test_empty(self):
        """Граничний випадок: порожня бібліотека."""
        empty = Library()
        self.assertEqual(empty.total_pages(), 0)
        self.assertIsNone(empty.longest())


if __name__ == "__main__":
    unittest.main()
