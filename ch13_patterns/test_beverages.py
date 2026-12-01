"""Тести до задачі 13.5 (Decorator)."""
import unittest

from ch13_patterns.beverages import (
    Addition, Beverage, Caramel, Espresso, Milk, Sugar, Tea)


class TestBeverages(unittest.TestCase):
    """Тести декораторів напоїв."""

    def test_base_drinks(self):
        """Базові напої без добавок."""
        self.assertEqual((Espresso().description(), Espresso().cost()),
                         ("Еспресо", 50))
        self.assertEqual(Tea().cost(), 30)

    def test_any_order_gives_same_price(self):
        """Порядок добавок не впливає на ціну, але видно в описі."""
        a = Caramel(Milk(Tea()))
        b = Milk(Caramel(Tea()))
        self.assertEqual(a.cost(), b.cost())
        self.assertEqual(a.description(), "Чай, молоко, карамель")
        self.assertEqual(b.description(), "Чай, карамель, молоко")

    def test_double_sugar(self):
        """Повторне застосування: подвійний цукор."""
        drink = Sugar(Sugar(Espresso()))
        self.assertEqual(drink.cost(), 60)
        self.assertEqual(drink.description(), "Еспресо, цукор, цукор")

    def test_extension_new_decorator(self):
        """Нова добавка без змін існуючих класів."""
        class Syrup(Addition):
            """Сироп."""

            NAME, PRICE = "сироп", 20
        drink = Syrup(Milk(Espresso()))
        self.assertEqual(drink.cost(), 80)
        self.assertIsInstance(drink, Beverage)


if __name__ == "__main__":
    unittest.main()
