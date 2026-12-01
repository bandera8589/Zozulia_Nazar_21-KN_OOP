"""Тести до задачі 8.5."""
import unittest

from ch08_composition.order import Order, Product


class TestOrder(unittest.TestCase):
    """Тести замовлення."""

    def setUp(self):
        """Готує товари."""
        self.milk = Product("Молоко", 40)
        self.bread = Product("Хліб", 30)

    def test_merge_same_products(self):
        """Однакові товари об'єднуються в один рядок."""
        o = Order()
        o.add(self.milk, 2)
        o.add(self.milk, 3)
        self.assertEqual(len(o.lines()), 1)
        self.assertEqual(o.lines()[0].qty, 5)

    def test_total(self):
        """Загальна вартість."""
        o = Order()
        o.add(self.milk, 2)
        o.add(self.bread, 1)
        self.assertEqual(o.total(), 110)
        self.assertEqual(Order().total(), 0)

    def test_lines_read_only(self):
        """lines() — кортеж, рядки незмінні."""
        o = Order()
        o.add(self.milk, 1)
        self.assertIsInstance(o.lines(), tuple)
        with self.assertRaises(AttributeError):
            o.lines()[0].qty = 100

    def test_invalid_qty(self):
        """Нульова кількість відхиляється."""
        with self.assertRaises(ValueError):
            Order().add(self.milk, 0)


if __name__ == "__main__":
    unittest.main()
