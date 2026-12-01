"""Тести до задачі 1.4."""
import unittest

from ch01_classes.book import Book


class TestBook(unittest.TestCase):
    """Тести класу Book."""

    def test_progress(self):
        """Звичайний випадок."""
        b = Book("A", "B", 200)
        b.read(50)
        self.assertEqual(b.progress(), 25)

    def test_not_beyond_last_page(self):
        """Граничний випадок: далі останньої сторінки не читається."""
        b = Book("A", "B", 10)
        b.read(100)
        self.assertEqual(b.current_page, 10)
        self.assertTrue(b.is_finished())

    def test_invalid_input(self):
        """Некоректні дані відхиляються."""
        with self.assertRaises(ValueError):
            Book("A", "B", 0)
        with self.assertRaises(ValueError):
            Book("A", "B", 5).read(-1)


if __name__ == "__main__":
    unittest.main()
