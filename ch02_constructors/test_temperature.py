"""Тести до задачі 2.2."""
import unittest

from ch02_constructors.temperature import Temperature


class TestTemperature(unittest.TestCase):
    """Тести класу Temperature."""

    def test_from_fahrenheit(self):
        """32 °F — це 0 °C."""
        self.assertAlmostEqual(Temperature.from_fahrenheit(32).celsius, 0)

    def test_from_kelvin_and_back(self):
        """Кельвіни й перетворення у Фаренгейти."""
        t = Temperature.from_kelvin(373.15)
        self.assertAlmostEqual(t.celsius, 100)
        self.assertAlmostEqual(t.to_fahrenheit(), 212)

    def test_is_valid_boundary(self):
        """Абсолютний нуль допустимий, нижче — ні."""
        self.assertTrue(Temperature.is_valid(-273.15))
        self.assertFalse(Temperature.is_valid(-273.16))

    def test_invalid(self):
        """Недопустима температура відхиляється."""
        with self.assertRaises(ValueError):
            Temperature(-300)


if __name__ == "__main__":
    unittest.main()
