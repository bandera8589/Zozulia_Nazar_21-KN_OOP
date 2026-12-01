"""Тести до задачі 6.4."""
import unittest

from ch06_polymorphism.payments import Card, Crypto, PayPal, cheapest


class TestPayments(unittest.TestCase):
    """Тести платіжних методів."""

    def test_pay_returns_total_and_fee(self):
        """pay() повертає (списано, комісія)."""
        self.assertEqual(Card().pay(1000), (1015.0, 15.0))
        self.assertEqual(PayPal().pay(1000), (1035.0, 35.0))
        self.assertEqual(Crypto().pay(1000), (1005.0, 5.0))

    def test_cheapest_depends_on_amount(self):
        """Для малої суми PayPal найдорожчий, найдешевший — Crypto."""
        methods = [Card(), PayPal(), Crypto()]
        self.assertIsInstance(cheapest(methods, 1000), Crypto)
        self.assertIsInstance(cheapest([Card(), PayPal()], 10), Card)

    def test_cheapest_empty(self):
        """Порожній список методів."""
        self.assertIsNone(cheapest([], 100))

    def test_invalid_amount(self):
        """Нульова й від'ємна суми відхиляються."""
        for bad in (0, -5):
            with self.assertRaises(ValueError):
                Card().pay(bad)


if __name__ == "__main__":
    unittest.main()
