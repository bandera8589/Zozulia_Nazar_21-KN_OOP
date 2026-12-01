"""Тести до задачі 3.7."""
import unittest

from ch03_encapsulation.inventory import Inventory


class TestInventory(unittest.TestCase):
    """Тести класу Inventory."""

    def test_add_remove_quantity(self):
        """Звичайний випадок."""
        inv = Inventory()
        inv.add("a", 10)
        inv.remove("a", 4)
        self.assertEqual(inv.quantity("a"), 6)

    def test_remove_all(self):
        """Граничний випадок: забрати все."""
        inv = Inventory()
        inv.add("a", 3)
        inv.remove("a", 3)
        self.assertEqual((inv.quantity("a"), inv.items()), (0, {}))

    def test_remove_too_much(self):
        """Забрати більше, ніж є, не можна."""
        inv = Inventory()
        inv.add("a", 3)
        with self.assertRaises(ValueError):
            inv.remove("a", 4)
        with self.assertRaises(ValueError):
            inv.remove("b", 1)

    def test_items_is_copy(self):
        """Зміна items() не впливає на склад."""
        inv = Inventory()
        inv.add("a", 1)
        inv.items()["a"] = 100
        self.assertEqual(inv.quantity("a"), 1)

    def test_invalid_qty(self):
        """Нульова кількість відхиляється."""
        with self.assertRaises(ValueError):
            Inventory().add("a", 0)


if __name__ == "__main__":
    unittest.main()
