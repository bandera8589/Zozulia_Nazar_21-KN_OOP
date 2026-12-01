"""Тести до задачі 3.9."""
import math
import unittest

from ch03_encapsulation.circle import Circle


class TestCircle(unittest.TestCase):
    """Тести класу Circle."""

    def test_area_value(self):
        """Значення площі."""
        self.assertAlmostEqual(Circle(2).area, 4 * math.pi)

    def test_cache(self):
        """Повторні читання не перераховують площу."""
        c = Circle(1)
        c.area, c.area, c.area
        self.assertEqual(c.compute_count, 1)

    def test_recompute_after_change(self):
        """Після зміни радіуса площа перераховується один раз."""
        c = Circle(1)
        c.area
        c.radius = 2
        self.assertAlmostEqual(c.area, 4 * math.pi)
        c.area
        self.assertEqual(c.compute_count, 2)

    def test_invalid_radius(self):
        """Нульовий і від'ємний радіус відхиляються."""
        for bad in (0, -1):
            with self.assertRaises(ValueError):
                Circle(bad)


if __name__ == "__main__":
    unittest.main()
