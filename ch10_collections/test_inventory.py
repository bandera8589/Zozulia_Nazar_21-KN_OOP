"""Тести до задачі 10.10."""
import unittest

from ch10_collections.inventory import Inventory


class TestInventory(unittest.TestCase):
    """Тести Inventory."""

    def test_validation(self):
        """Кількість має бути невід'ємним цілим."""
        inv = Inventory()
        for bad in (-1, 1.5, "3", True):
            with self.assertRaises(ValueError):
                inv["x"] = bad
        inv["x"] = 0
        self.assertEqual(inv["x"], 0)

    def test_free_methods(self):
        """get, pop, update, items працюють без реалізації."""
        inv = Inventory({"a": 1})
        inv.update({"b": 2})
        self.assertEqual(inv.get("a"), 1)
        self.assertEqual(inv.get("z", 7), 7)
        self.assertEqual(inv.pop("b"), 2)
        self.assertEqual(list(inv.items()), [("a", 1)])

    def test_update_validates(self):
        """update() теж проходить через валідацію."""
        with self.assertRaises(ValueError):
            Inventory({"a": -5})

    def test_eq_with_dict(self):
        """Порівняння з dict та іншим складом."""
        self.assertEqual(Inventory({"a": 1}), {"a": 1})
        self.assertEqual(Inventory({"a": 1}), Inventory({"a": 1}))
        self.assertNotEqual(Inventory({"a": 1}), {"a": 2})

    def test_total_len_del(self):
        """total(), len, видалення, KeyError."""
        inv = Inventory({"a": 2, "b": 3})
        self.assertEqual((inv.total(), len(inv)), (5, 2))
        del inv["a"]
        self.assertEqual(inv.total(), 3)
        with self.assertRaises(KeyError):
            inv["a"]


if __name__ == "__main__":
    unittest.main()
