"""Тести до задачі 1.1."""
import unittest

from ch01_classes.point import Point


class TestPoint(unittest.TestCase):
    """Тести класу Point."""

    def test_distance(self):
        """Звичайний випадок: трикутник 3-4-5."""
        self.assertEqual(Point(0, 0).distance_to(Point(3, 4)), 5)

    def test_move_and_independence(self):
        """Зсув однієї точки не змінює іншу."""
        a, b = Point(1, 1), Point(1, 1)
        a.move(2, -1)
        self.assertEqual((a.x, a.y, b.x, b.y), (3, 0, 1, 1))

    def test_is_origin(self):
        """Граничний випадок: початок координат і зсув від нього."""
        p = Point()
        self.assertTrue(p.is_origin())
        p.move(0, 0.1)
        self.assertFalse(p.is_origin())

    def test_distance_to_self_is_zero(self):
        """Відстань до самої себе дорівнює нулю."""
        p = Point(2, 5)
        self.assertEqual(p.distance_to(p), 0)


if __name__ == "__main__":
    unittest.main()
