"""Тести до задачі 1.8."""
import unittest

from ch01_classes.product import Product


class TestProduct(unittest.TestCase):
    """Тести класу Product."""

    def test_final_price_and_total(self):
        """Звичайний випадок."""
        p = Product("Молоко", 100, 10)
        self.assertEqual((p.final_price(), p.total(3)), (90, 270))

    def test_default_discount_zero(self):
        """Знижка за замовчуванням — 0."""
        self.assertEqual(Product("Хліб", 30).final_price(), 30)

    def test_discount_bounds(self):
        """Межі 0 і 100 допустимі, поза ними — помилка."""
        p = Product("X", 10)
        p.set_discount(100)
        self.assertEqual(p.final_price(), 0)
        with self.assertRaises(ValueError):
            p.set_discount(101)

    def test_negative_quantity(self):
        """Від'ємна кількість відхиляється."""
        with self.assertRaises(ValueError):
            Product("X", 10).total(-1)


if __name__ == "__main__":
    unittest.main()
