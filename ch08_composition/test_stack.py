"""Тести до задачі 8.6."""
import unittest

from ch08_composition.stack import Stack


class TestStack(unittest.TestCase):
    """Тести стека."""

    def test_lifo(self):
        """Порядок LIFO."""
        s = Stack()
        s.push(1)
        s.push(2)
        self.assertEqual((s.peek(), s.pop(), s.pop()), (2, 2, 1))

    def test_empty(self):
        """Порожній стек: pop і peek — IndexError."""
        s = Stack()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()

    def test_no_list_methods(self):
        """Зайві методи list недоступні."""
        s = Stack()
        for name in ("append", "insert", "sort", "remove", "extend"):
            self.assertFalse(hasattr(s, name), name)

    def test_not_a_list(self):
        """Стек не є списком."""
        self.assertNotIsInstance(Stack(), list)

    def test_size(self):
        """Розмір змінюється після push і pop."""
        s = Stack()
        s.push("a")
        self.assertEqual(s.size(), 1)
        s.pop()
        self.assertEqual(s.size(), 0)


if __name__ == "__main__":
    unittest.main()
