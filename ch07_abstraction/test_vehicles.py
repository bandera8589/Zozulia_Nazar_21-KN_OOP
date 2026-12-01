"""Тести до задачі 7.4."""
import unittest

from ch07_abstraction.vehicles import Bicycle, Car, Plane, Vehicle


class TestVehicles(unittest.TestCase):
    """Тести транспорту."""

    def test_abstract(self):
        """Vehicle() створити не можна."""
        with self.assertRaises(TypeError):
            Vehicle()

    def test_max_speed(self):
        """Властивість max_speed у реалізацій."""
        self.assertEqual([Car().max_speed, Bicycle().max_speed,
                          Plane().max_speed], [180, 25, 800])

    def test_travel_time(self):
        """Час у дорозі, зокрема нульова відстань."""
        self.assertEqual(Car().travel_time(360), 2)
        self.assertEqual(Bicycle().travel_time(0), 0)

    def test_negative_distance(self):
        """Від'ємна відстань відхиляється."""
        with self.assertRaises(ValueError):
            Plane().travel_time(-1)


if __name__ == "__main__":
    unittest.main()
