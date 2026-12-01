"""Тести до задачі 4.10."""
import unittest

from ch04_magic_methods.bag import Bag


class TestBag(unittest.TestCase):
    """Тести класу Bag."""

    def test_counts_and_len(self):
        """Кількості, len, in."""
        b = Bag("aabc")
        self.assertEqual((b["a"], b["b"], b["z"]), (2, 1, 0))
        self.assertEqual(len(b), 4)
        self.assertIn("c", b)
        self.assertNotIn("z", b)

    def test_setitem(self):
        """Присвоєння кількості; нуль видаляє елемент."""
        b = Bag()
        b["x"] = 3
        self.assertEqual(len(b), 3)
        b["x"] = 0
        self.assertNotIn("x", b)

    def test_add_new_object(self):
        """Злиття створює новий об'єкт і не змінює операнди."""
        a, b = Bag("aab"), Bag("bcc")
        c = a + b
        self.assertEqual((c["a"], c["b"], c["c"]), (2, 2, 2))
        self.assertEqual(len(a), 3)

    def test_eq_and_iter(self):
        """Рівність і обхід із повторами."""
        self.assertEqual(Bag("aab"), Bag("baa"))
        self.assertNotEqual(Bag("aab"), Bag("ab"))
        self.assertEqual(sorted(Bag("aab")), ["a", "a", "b"])

    def test_invalid(self):
        """Від'ємна кількість і несумісний тип."""
        with self.assertRaises(ValueError):
            Bag()["a"] = -1
        with self.assertRaises(ValueError):
            Bag()["a"] = 1.5
        with self.assertRaises(TypeError):
            Bag("a") + "a"


if __name__ == "__main__":
    unittest.main()
