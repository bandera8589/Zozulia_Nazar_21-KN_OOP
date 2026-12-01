"""Тести до задачі 4.1."""
import unittest

from ch04_magic_methods.vector import Vector


class TestVector(unittest.TestCase):
    """Тести класу Vector."""

    def test_arithmetic(self):
        """Додавання, віднімання, унарний мінус."""
        a, b = Vector(1, 2), Vector(3, 4)
        self.assertEqual(a + b, Vector(4, 6))
        self.assertEqual(b - a, Vector(2, 2))
        self.assertEqual(-a, Vector(-1, -2))

    def test_operands_unchanged(self):
        """Оператори повертають нові об'єкти."""
        a, b = Vector(1, 2), Vector(3, 4)
        c = a + b
        self.assertIsNot(c, a)
        self.assertEqual((a, b), (Vector(1, 2), Vector(3, 4)))

    def test_scalar_both_sides(self):
        """Множення на число зліва й справа."""
        self.assertEqual(Vector(1, 2) * 3, Vector(3, 6))
        self.assertEqual(3 * Vector(1, 2), Vector(3, 6))

    def test_abs_dot_hash(self):
        """Довжина, скалярний добуток, хеш."""
        self.assertEqual(abs(Vector(3, 4)), 5)
        self.assertEqual(Vector(1, 2).dot(Vector(3, 4)), 11)
        self.assertEqual(len({Vector(1, 1), Vector(1, 1)}), 1)

    def test_incompatible_types(self):
        """Несумісні типи: NotImplemented → TypeError / False."""
        with self.assertRaises(TypeError):
            Vector(1, 2) + 5
        with self.assertRaises(TypeError):
            Vector(1, 2) * "a"
        self.assertFalse(Vector(1, 2) == (1, 2))

    def test_invalid_init(self):
        """Нечислові координати відхиляються."""
        with self.assertRaises(ValueError):
            Vector("a", 1)

    def test_str_repr(self):
        """Рядкові подання."""
        self.assertEqual(str(Vector(1, 2)), "(1, 2)")
        self.assertEqual(repr(Vector(1, 2)), "Vector(1, 2)")


if __name__ == "__main__":
    unittest.main()
