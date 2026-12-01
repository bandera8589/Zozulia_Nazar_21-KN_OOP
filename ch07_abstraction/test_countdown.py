"""Тести до задачі 7.8."""
import unittest

from ch07_abstraction.countdown import Countdown


class TestCountdown(unittest.TestCase):
    """Тести Countdown."""

    def test_len_and_getitem(self):
        """Довжина й індексація (включно з від'ємними індексами)."""
        c = Countdown(3)
        self.assertEqual(len(c), 3)
        self.assertEqual([c[0], c[1], c[2], c[-1]], [3, 2, 1, 1])

    def test_free_methods(self):
        """Обхід, in, index, count, reversed працюють без реалізації."""
        c = Countdown(4)
        self.assertEqual(list(c), [4, 3, 2, 1])
        self.assertIn(2, c)
        self.assertNotIn(7, c)
        self.assertEqual((c.index(3), c.count(1)), (1, 1))
        self.assertEqual(list(reversed(c)), [1, 2, 3, 4])

    def test_empty(self):
        """Граничний випадок: Countdown(0)."""
        c = Countdown(0)
        self.assertEqual((len(c), list(c)), (0, []))

    def test_invalid(self):
        """Некоректні дані й вихід за межі."""
        with self.assertRaises(ValueError):
            Countdown(-1)
        with self.assertRaises(IndexError):
            Countdown(2)[2]


if __name__ == "__main__":
    unittest.main()
