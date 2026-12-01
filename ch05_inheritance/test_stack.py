"""Тести до задачі 5.9."""
import unittest

from ch05_inheritance.stack import (
    CountingStack, LimitedStack, Stack, StackFullError)


class TestStack(unittest.TestCase):
    """Тести стеків."""

    def test_base_stack(self):
        """Базовий стек: LIFO і порожній стек."""
        s = Stack()
        s.push(1)
        s.push(2)
        self.assertEqual((s.pop(), s.pop()), (2, 1))
        with self.assertRaises(IndexError):
            s.pop()

    def test_limited_overflow(self):
        """Переповнення: до ліміту можна, далі — виняток."""
        s = LimitedStack(2)
        s.push(1)
        s.push(2)
        with self.assertRaises(StackFullError):
            s.push(3)
        self.assertEqual(s.size(), 2)

    def test_limited_frees_space(self):
        """Після pop місце звільняється."""
        s = LimitedStack(1)
        s.push(1)
        s.pop()
        s.push(2)
        self.assertEqual(s.size(), 1)

    def test_counting(self):
        """Лічильник рахує push, але не pop."""
        s = CountingStack()
        s.push(1)
        s.push(2)
        s.pop()
        self.assertEqual((s.push_count, s.size()), (2, 1))

    def test_isinstance_and_invalid(self):
        """Нащадки є Stack; некоректний ліміт відхиляється."""
        self.assertIsInstance(LimitedStack(1), Stack)
        self.assertIsInstance(CountingStack(), Stack)
        with self.assertRaises(ValueError):
            LimitedStack(0)


if __name__ == "__main__":
    unittest.main()
