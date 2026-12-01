"""Тести до задачі 7.1."""
import math
import unittest

from ch07_abstraction.shapes import Circle, Rect, Shape


class TestShapes(unittest.TestCase):
    """Тести абстрактної фігури."""

    def test_cannot_instantiate_abstract(self):
        """Shape() кидає TypeError."""
        with self.assertRaises(TypeError):
            Shape()

    def test_incomplete_subclass(self):
        """Нащадок без реалізації абстрактних методів теж не створюється."""
        class Half(Shape):
            """Нащадок із однією реалізацією."""

            def area(self):
                """Площа."""
                return 0
        with self.assertRaises(TypeError):
            Half()

    def test_implementations(self):
        """Реалізації рахують площу й периметр."""
        self.assertEqual((Rect(2, 3).area(), Rect(2, 3).perimeter()), (6, 10))
        self.assertAlmostEqual(Circle(1).area(), math.pi)

    def test_describe(self):
        """describe() використовує абстрактні методи нащадка."""
        self.assertEqual(Rect(2, 3).describe(),
                         "Rect: площа 6.00, периметр 10.00")
        self.assertIsInstance(Circle(1), Shape)

    def test_invalid(self):
        """Некоректні розміри."""
        with self.assertRaises(ValueError):
            Rect(0, 1)
        with self.assertRaises(ValueError):
            Circle(-1)


if __name__ == "__main__":
    unittest.main()
