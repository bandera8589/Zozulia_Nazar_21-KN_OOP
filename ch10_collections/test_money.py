"""Тести до задачі 10.2."""
import dataclasses
import unittest

from ch10_collections.money import Money


class TestMoney(unittest.TestCase):
    """Тести Money."""

    def test_add_returns_new_object(self):
        """add() не змінює операнди."""
        a, b = Money(10), Money(5)
        c = a.add(b)
        self.assertEqual((a.amount, b.amount, c.amount), (10, 5, 15))
        self.assertIsNot(c, a)

    def test_hashable(self):
        """Множина й ключ словника."""
        self.assertEqual(len({Money(10), Money(10)}), 1)
        self.assertEqual({Money(10): "x"}[Money(10)], "x")

    def test_frozen(self):
        """Спроба змінити поле — FrozenInstanceError."""
        with self.assertRaises(dataclasses.FrozenInstanceError):
            Money(1).amount = 2

    def test_validation(self):
        """Від'ємна сума, порожня валюта, різні валюти."""
        with self.assertRaises(ValueError):
            Money(-1)
        with self.assertRaises(ValueError):
            Money(1, "")
        with self.assertRaises(ValueError):
            Money(1).add(Money(1, "USD"))

    def test_zero_allowed(self):
        """Межа: нуль допустимий."""
        self.assertEqual(Money(0).amount, 0)


if __name__ == "__main__":
    unittest.main()
