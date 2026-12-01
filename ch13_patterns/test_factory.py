"""Тести до задачі 13.2 (Factory)."""
import math
import unittest

from ch13_patterns.factory import Shape, ShapeFactory


class TestFactory(unittest.TestCase):
    """Тести ShapeFactory."""

    def test_builtin_kinds(self):
        """Вбудовані види створюються з правильною площею."""
        f = ShapeFactory()
        self.assertAlmostEqual(f.create("circle", 1).area(), math.pi)
        self.assertEqual(f.create("rect", 2, 3).area(), 6)
        self.assertEqual(f.create("square", 4).area(), 16)

    def test_unknown_kind(self):
        """Невідомий вид — ValueError."""
        with self.assertRaises(ValueError):
            ShapeFactory().create("hexagon")

    def test_register_new_kind_without_changing_factory(self):
        """Новий вид додається через register()."""
        class Triangle(Shape):
            """Прямокутний трикутник."""

            def __init__(self, base, height):
                """Створює трикутник."""
                self.base, self.height = base, height

            def area(self):
                """Площа трикутника."""
                return self.base * self.height / 2
        f = ShapeFactory()
        f.register("triangle", Triangle)
        self.assertEqual(f.create("triangle", 4, 3).area(), 6)

    def test_all_are_shapes(self):
        """Клієнт працює лише з абстракцією Shape."""
        f = ShapeFactory()
        self.assertIsInstance(f.create("square", 1), Shape)

    def test_wrong_arguments(self):
        """Неправильні аргументи — TypeError від створюваного класу."""
        with self.assertRaises(TypeError):
            ShapeFactory().create("rect", 1)


if __name__ == "__main__":
    unittest.main()
