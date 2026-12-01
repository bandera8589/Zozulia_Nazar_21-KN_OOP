"""Тести до задачі 5.4."""
import unittest

from ch05_inheritance.shape import Rectangle, Shape, Square


class TestShape(unittest.TestCase):
    """Тести ієрархії Shape."""

    def test_areas(self):
        """Площі фігур."""
        self.assertEqual(Shape("x").area(), 0)
        self.assertEqual(Rectangle(2, 3).area(), 6)
        self.assertEqual(Square(4).area(), 16)

    def test_square_via_rectangle_init(self):
        """Квадрат має однакові сторони й ім'я."""
        s = Square(5)
        self.assertEqual((s.width, s.height, s.name), (5, 5, "Квадрат"))

    def test_isinstance_chain(self):
        """Square — Rectangle і Shape; Rectangle — не Square."""
        s = Square(1)
        self.assertIsInstance(s, Rectangle)
        self.assertIsInstance(s, Shape)
        self.assertNotIsInstance(Rectangle(1, 2), Square)

    def test_invalid(self):
        """Некоректні сторони."""
        with self.assertRaises(ValueError):
            Square(0)
        with self.assertRaises(ValueError):
            Rectangle(1, -1)


if __name__ == "__main__":
    unittest.main()
