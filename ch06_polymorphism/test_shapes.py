"""Тести до задачі 6.1."""
import math
import unittest

from ch06_polymorphism.shapes import (
    Circle, Rectangle, Triangle, largest, sorted_by_area, total_area)


class TestShapes(unittest.TestCase):
    """Тести фігур."""

    def setUp(self):
        """Готує змішаний список фігур."""
        self.circle = Circle(1)
        self.rect = Rectangle(3, 3)
        self.tri = Triangle(3, 4, 5)
        self.shapes = [self.rect, self.circle, self.tri]

    def test_areas_perimeters(self):
        """Площі й периметри."""
        self.assertAlmostEqual(self.circle.area(), math.pi)
        self.assertEqual(self.rect.perimeter(), 12)
        self.assertEqual((self.tri.area(), self.tri.perimeter()), (6, 12))

    def test_total_and_largest(self):
        """Сумарна площа та найбільша фігура."""
        self.assertAlmostEqual(total_area(self.shapes), 15 + math.pi)
        self.assertIs(largest(self.shapes), self.rect)

    def test_sorted(self):
        """Сортування за площею."""
        self.assertEqual(sorted_by_area(self.shapes),
                         [self.circle, self.tri, self.rect])

    def test_empty(self):
        """Граничний випадок: порожній список."""
        self.assertEqual(total_area([]), 0)
        self.assertIsNone(largest([]))

    def test_invalid(self):
        """Некоректні фігури."""
        with self.assertRaises(ValueError):
            Circle(0)
        with self.assertRaises(ValueError):
            Triangle(1, 1, 5)


if __name__ == "__main__":
    unittest.main()
