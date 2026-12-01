"""Перевірки до задачі 12.1 (через assert)."""
import unittest

from ch12_grasp.order import Order, OrderLine, Product


class TestOrder(unittest.TestCase):
    """Перевірки Information Expert."""

    def test_subtotal(self):
        """Вартість рядка рахує сам рядок."""
        assert OrderLine(Product("a", 10), 3).subtotal() == 30

    def test_total_with_discount(self):
        """Знижка застосовується до суми рядків."""
        order = Order(10)
        order.add(Product("a", 100), 1)
        order.add(Product("b", 50), 2)
        assert order.total() == 180

    def test_empty_order_and_bounds(self):
        """Порожнє замовлення — 0; знижка 100 % — 0."""
        assert Order().total() == 0
        full = Order(100)
        full.add(Product("a", 10), 1)
        assert full.total() == 0

    def test_invalid(self):
        """Некоректні дані відхиляються."""
        for bad in (lambda: Order(101), lambda: Product("a", -1),
                    lambda: OrderLine(Product("a", 1), 0)):
            try:
                bad()
            except ValueError:
                continue
            raise AssertionError("очікувався ValueError")


if __name__ == "__main__":
    unittest.main()
