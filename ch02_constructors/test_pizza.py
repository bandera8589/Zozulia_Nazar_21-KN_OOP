"""Тести до задачі 2.9."""
import unittest

from ch02_constructors.pizza import Pizza


class TestPizza(unittest.TestCase):
    """Тести класу Pizza."""

    def test_chain_and_price(self):
        """Ланцюжок add() і розрахунок ціни."""
        p = Pizza().add("сир").add("гриби")
        self.assertEqual(p.toppings, ["сир", "гриби"])
        self.assertEqual(p.price(), 150)

    def test_no_shared_list(self):
        """Два об'єкти не ділять список добавок."""
        a, b = Pizza(), Pizza()
        a.add("сир")
        self.assertEqual(b.toppings, [])

    def test_input_list_is_copied(self):
        """Переданий список копіюється."""
        source = ["сир"]
        p = Pizza(30, source)
        source.append("гриби")
        self.assertEqual(p.toppings, ["сир"])

    def test_invalid_size(self):
        """Невідомий розмір відхиляється."""
        with self.assertRaises(ValueError):
            Pizza(10)


if __name__ == "__main__":
    unittest.main()
