"""Тести до задачі 10.4."""
import unittest

from ch10_collections.iterators import Countdown, Fibonacci


class TestIterators(unittest.TestCase):
    """Тести Fibonacci і Countdown."""

    def test_fibonacci_values(self):
        """Перші числа Фібоначчі."""
        self.assertEqual(list(Fibonacci(8)), [0, 1, 1, 2, 3, 5, 8, 13])
        self.assertEqual(list(Fibonacci(0)), [])

    def test_fibonacci_is_exhausted(self):
        """Другий обхід того самого об'єкта порожній."""
        fib = Fibonacci(5)
        self.assertEqual(len(list(fib)), 5)
        self.assertEqual(list(fib), [])

    def test_fibonacci_manual_next(self):
        """next() і StopIteration."""
        fib = Fibonacci(1)
        self.assertEqual(next(fib), 0)
        with self.assertRaises(StopIteration):
            next(fib)

    def test_countdown_repeatable(self):
        """Countdown можна обходити багато разів."""
        cd = Countdown(3)
        self.assertEqual(list(cd), [3, 2, 1])
        self.assertEqual(list(cd), [3, 2, 1])
        self.assertEqual(list(Countdown(0)), [])

    def test_invalid(self):
        """Від'ємне n у Fibonacci."""
        with self.assertRaises(ValueError):
            Fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
