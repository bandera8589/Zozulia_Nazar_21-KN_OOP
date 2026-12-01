"""Тести до задачі 10.3."""
import unittest
from dataclasses import dataclass

from ch10_collections.cart import Cart


class TestCart(unittest.TestCase):
    """Тести Cart."""

    def test_total(self):
        """Загальна вартість; порожній кошик — 0."""
        c = Cart()
        c.add("a", 10, 2)
        c.add("b", 5)
        self.assertEqual(c.total(), 25)
        self.assertEqual(Cart().total(), 0)

    def test_carts_do_not_share_list(self):
        """Два кошики мають різні списки."""
        a, b = Cart(), Cart()
        a.add("x", 1)
        self.assertEqual(b.items, [])
        self.assertIsNot(a.items, b.items)

    def test_mutable_default_is_forbidden(self):
        """items: list = [] у dataclass заборонено (ValueError)."""
        with self.assertRaises(ValueError):
            @dataclass
            class Bad:
                """Некоректний dataclass."""

                items: list = []

    def test_invalid(self):
        """Некоректні ціна й кількість."""
        with self.assertRaises(ValueError):
            Cart().add("a", -1)
        with self.assertRaises(ValueError):
            Cart().add("a", 1, 0)


if __name__ == "__main__":
    unittest.main()
