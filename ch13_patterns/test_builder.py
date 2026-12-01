"""Тести до задачі 13.3 (Builder)."""
import dataclasses
import unittest

from ch13_patterns.builder import Pizza, PizzaBuilder, PizzaDirector


class TestBuilder(unittest.TestCase):
    """Тести PizzaBuilder і PizzaDirector."""

    def test_build(self):
        """Збирання зі всіх кроків."""
        pizza = PizzaBuilder().size(30).sauce("a").topping("x").build()
        self.assertEqual(pizza, Pizza(30, "a", ("x",)))

    def test_required_parameters(self):
        """Без розміру або соусу — ValueError."""
        with self.assertRaises(ValueError):
            PizzaBuilder().sauce("a").build()
        with self.assertRaises(ValueError):
            PizzaBuilder().size(30).build()

    def test_pizza_is_immutable(self):
        """Піца незмінна."""
        pizza = PizzaBuilder().size(30).sauce("a").build()
        with self.assertRaises(dataclasses.FrozenInstanceError):
            pizza.size = 40
        self.assertEqual(pizza.toppings, ())

    def test_director_recipes(self):
        """Готові рецепти."""
        d = PizzaDirector(PizzaBuilder())
        self.assertEqual(d.margherita().toppings, ("моцарела",))

    def test_extension_new_recipe_without_changes(self):
        """Новий рецепт будується з білдера без змін існуючих класів."""
        veggie = PizzaBuilder().size(25).sauce("песто").topping("овочі")
        self.assertEqual(veggie.build().toppings, ("овочі",))

    def test_invalid_size(self):
        """Некоректний розмір."""
        with self.assertRaises(ValueError):
            PizzaBuilder().size(0)


if __name__ == "__main__":
    unittest.main()
