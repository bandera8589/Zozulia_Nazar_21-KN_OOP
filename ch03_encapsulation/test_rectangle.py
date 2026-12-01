"""Тести до задачі 3.5."""
import unittest

from ch03_encapsulation.rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Тести класу Rectangle."""

    def test_area_perimeter(self):
        """Звичайний випадок."""
        r = Rectangle(2, 3)
        self.assertEqual((r.area, r.perimeter), (6, 10))

    def test_recalculated_after_change(self):
        """Обчислювані властивості реагують на зміну сторін."""
        r = Rectangle(2, 3)
        r.width = 10
        self.assertEqual(r.area, 30)

    def test_invalid_sides(self):
        """Нуль і від'ємні сторони відхиляються (і в конструкторі)."""
        r = Rectangle(1, 1)
        for bad in (0, -2):
            with self.assertRaises(ValueError):
                r.height = bad
        with self.assertRaises(ValueError):
            Rectangle(0, 5)

    def test_area_read_only(self):
        """Площу не можна присвоїти."""
        with self.assertRaises(AttributeError):
            Rectangle(1, 1).area = 5


if __name__ == "__main__":
    unittest.main()
