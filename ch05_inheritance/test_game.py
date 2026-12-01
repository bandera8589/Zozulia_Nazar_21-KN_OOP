"""Тести до задачі 5.10."""
import unittest

from ch05_inheritance.game import Armor, Inventory, Item, Potion, Weapon


class TestInventory(unittest.TestCase):
    """Тести інвентаря."""

    def setUp(self):
        """Готує інвентар із чотирма предметами."""
        self.inv = Inventory()
        self.sword = Weapon("Меч", 5, 30)
        for item in (self.sword, Weapon("Лук", 2, 20),
                     Potion("Зілля", 1, 50), Armor("Щит", 8, 15)):
            self.inv.add(item)

    def test_total_weight(self):
        """Сумарна вага."""
        self.assertEqual(self.inv.total_weight(), 16)

    def test_of_type(self):
        """Фільтр за типом через isinstance."""
        self.assertEqual(len(self.inv.of_type(Weapon)), 2)
        self.assertEqual(len(self.inv.of_type(Item)), 4)
        self.assertEqual(len(self.inv.of_type(Armor)), 1)

    def test_strongest_weapon(self):
        """Найсильніша зброя; без зброї — None."""
        self.assertIs(self.inv.strongest_weapon(), self.sword)
        self.assertIsNone(Inventory().strongest_weapon())

    def test_empty_inventory(self):
        """Граничний випадок: порожній інвентар."""
        self.assertEqual(Inventory().total_weight(), 0)

    def test_invalid(self):
        """Не предмет і від'ємна вага відхиляються."""
        with self.assertRaises(TypeError):
            self.inv.add("меч")
        with self.assertRaises(ValueError):
            Item("X", -1)


if __name__ == "__main__":
    unittest.main()
