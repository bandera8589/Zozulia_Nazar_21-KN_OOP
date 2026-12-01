"""Тести до задачі 1.7."""
import unittest

from ch01_classes.stack import Stack


class TestStack(unittest.TestCase):
    """Тести класу Stack."""

    def test_lifo(self):
        """Звичайний випадок: останній зайшов — перший вийшов."""
        s = Stack()
        s.push(1)
        s.push(2)
        self.assertEqual((s.pop(), s.pop()), (2, 1))

    def test_empty(self):
        """Граничний випадок: порожній стек."""
        s = Stack()
        self.assertIsNone(s.pop())
        self.assertIsNone(s.peek())
        self.assertTrue(s.is_empty())

    def test_peek_keeps_item(self):
        """peek не знімає елемент."""
        s = Stack()
        s.push(7)
        self.assertEqual((s.peek(), s.size()), (7, 1))

    def test_invalid_type(self):
        """Не ціле число відхиляється."""
        with self.assertRaises(TypeError):
            Stack().push("a")


if __name__ == "__main__":
    unittest.main()
