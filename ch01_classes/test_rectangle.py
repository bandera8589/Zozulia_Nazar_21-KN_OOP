"""Тести до задачі 1.2."""
import unittest

from ch01_classes.rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Тести класу Rectangle."""

    def test_area_and_perimeter(self):
        """Звичайний випадок."""
        r = Rectangle(2, 3)
        self.assertEqual((r.area(), r.perimeter()), (6, 10))

    def test_is_square(self):
        """Квадрат і не квадрат."""
        self.assertTrue(Rectangle(4, 4).is_square())
        self.assertFalse(Rectangle(4, 5).is_square())

    def test_invalid_sides(self):
        """Нуль і від'ємні значення відхиляються."""
        with self.assertRaises(ValueError):
            Rectangle(0, 5)
        with self.assertRaises(ValueError):
            Rectangle(3, -1)


if __name__ == "__main__":
    unittest.main()
