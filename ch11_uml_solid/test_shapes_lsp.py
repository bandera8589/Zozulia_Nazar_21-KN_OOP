"""Тести до задачі 11.6."""
import unittest

from ch11_uml_solid.shapes_lsp import (
    Rectangle, Shape, Square, stretch, total_area)


class TestLsp(unittest.TestCase):
    """Тести підстановки фігур."""

    def test_stretch_expectation_holds(self):
        """stretch(rect) завжди повертає 20 — очікування не ламається."""
        self.assertEqual(stretch(Rectangle(1, 1)), 20)
        self.assertEqual(stretch(Rectangle(10, 2)), 20)

    def test_square_is_not_a_rectangle(self):
        """Квадрат не наслідує Rectangle, тож у stretch() не потрапить."""
        self.assertNotIsInstance(Square(2), Rectangle)
        self.assertIsInstance(Square(2), Shape)
        self.assertFalse(hasattr(Square(2), "resized"))

    def test_any_shape_substitutable(self):
        """Функція над Shape працює з обома типами."""
        self.assertEqual(total_area([Rectangle(2, 3), Square(2)]), 10)
        self.assertEqual(total_area([]), 0)

    def test_immutability(self):
        """resized/scaled повертають нові об'єкти й не змінюють старі."""
        r, s = Rectangle(1, 2), Square(2)
        r.resized(5, 5)
        self.assertEqual(s.scaled(3).area(), 36)
        self.assertEqual((r.width, r.height, s.side), (1, 2, 2))

    def test_invalid(self):
        """Некоректні сторони."""
        with self.assertRaises(ValueError):
            Square(0)
        with self.assertRaises(ValueError):
            Rectangle(-1, 1)


if __name__ == "__main__":
    unittest.main()
