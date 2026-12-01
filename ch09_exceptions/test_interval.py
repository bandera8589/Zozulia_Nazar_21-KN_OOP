"""Тести до задачі 9.8."""
import unittest

from ch09_exceptions.interval import Interval, InvariantError


class TestInterval(unittest.TestCase):
    """Тести Interval."""

    def test_valid_operations(self):
        """Коректні операції змінюють інтервал."""
        i = Interval(1, 5)
        i.shift(2)
        i.widen(1)
        i.set_lo(3)
        self.assertEqual((i.lo, i.hi), (3, 8))

    def test_invalid_does_not_change(self):
        """Порушення інваріанта: помилка й незмінний об'єкт."""
        i = Interval(1, 5)
        for action in (lambda: i.set_lo(6), lambda: i.widen(-3)):
            with self.assertRaises(InvariantError):
                action()
            self.assertEqual((i.lo, i.hi), (1, 5))

    def test_boundary_lo_equals_hi(self):
        """Межа інваріанта: lo == hi допустимо."""
        i = Interval(1, 5)
        i.widen(-2)
        self.assertEqual((i.lo, i.hi), (3, 3))
        Interval(2, 2)

    def test_invalid_constructor(self):
        """Інтервал із lo > hi не створюється."""
        with self.assertRaises(InvariantError):
            Interval(5, 1)


if __name__ == "__main__":
    unittest.main()
