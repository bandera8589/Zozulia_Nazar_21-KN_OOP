"""Тести до задачі 1.3."""
import unittest

from ch01_classes.counter import Counter


class TestCounter(unittest.TestCase):
    """Тести класу Counter."""

    def test_increment(self):
        """Звичайний випадок."""
        c = Counter()
        c.increment()
        c.increment()
        self.assertEqual(c.value(), 2)

    def test_decrement_not_below_zero(self):
        """Граничний випадок: нижче нуля не опускається."""
        c = Counter()
        c.decrement()
        self.assertEqual(c.value(), 0)

    def test_reset(self):
        """Скидання повертає нуль."""
        c = Counter()
        c.increment()
        c.reset()
        self.assertEqual(c.value(), 0)

    def test_independent(self):
        """Лічильники не залежать один від одного."""
        a, b = Counter(), Counter()
        a.increment()
        self.assertEqual(b.value(), 0)


if __name__ == "__main__":
    unittest.main()
