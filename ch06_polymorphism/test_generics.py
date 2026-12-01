"""Тести до задачі 6.8."""
import unittest

from ch06_polymorphism.generics import TypedList, Version, largest


class TestLargest(unittest.TestCase):
    """Тести largest()."""

    def test_numbers_and_strings(self):
        """Числа та рядки."""
        self.assertEqual(largest([3, 9, 4]), 9)
        self.assertEqual(largest(["a", "zz", "b"]), "zz")

    def test_key(self):
        """Параметр key."""
        self.assertEqual(largest(["aaa", "b", "cc"], key=len), "aaa")

    def test_custom_class(self):
        """Власний клас із __lt__."""
        winner = largest([Version(2), Version(5), Version(3)])
        self.assertEqual(winner.number, 5)

    def test_empty(self):
        """Порожня послідовність."""
        with self.assertRaises(ValueError):
            largest([])


class TestTypedList(unittest.TestCase):
    """Тести TypedList."""

    def test_accepts_only_type(self):
        """Правильний тип приймається, інший — TypeError."""
        t = TypedList(int)
        t.append(1)
        with self.assertRaises(TypeError):
            t.append("2")
        self.assertEqual(len(t), 1)

    def test_subclass_accepted_and_iteration(self):
        """Підкласи приймаються; список ітерується й індексується."""
        t = TypedList(int)
        t.append(True)
        t.append(5)
        self.assertEqual(list(t), [True, 5])
        self.assertEqual(t[1], 5)


if __name__ == "__main__":
    unittest.main()
