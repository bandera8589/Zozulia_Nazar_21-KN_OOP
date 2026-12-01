"""Тести до задачі 1.9."""
import unittest

from ch01_classes.car import Car


class TestCar(unittest.TestCase):
    """Тести класу Car."""

    def test_drive_uses_fuel(self):
        """Звичайний випадок."""
        c = Car("A", 50, 10)
        c.refuel(20)
        self.assertEqual(c.drive(100), 100)
        self.assertAlmostEqual(c.fuel, 10)

    def test_drive_limited_by_fuel(self):
        """Граничний випадок: пального не вистачає."""
        c = Car("A", 50, 10)
        c.refuel(5)
        self.assertEqual(c.drive(1000), 50)
        self.assertEqual(c.range_left(), 0)

    def test_refuel_limited_by_tank(self):
        """Заправка не перевищує місткість бака."""
        c = Car("A", 40, 10)
        c.refuel(100)
        self.assertEqual(c.fuel, 40)

    def test_invalid(self):
        """Некоректні дані відхиляються."""
        with self.assertRaises(ValueError):
            Car("A", 0, 10)
        with self.assertRaises(ValueError):
            Car("A", 40, 10).refuel(-1)


if __name__ == "__main__":
    unittest.main()
