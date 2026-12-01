"""Тести до задачі 3.2."""
import unittest

from ch03_encapsulation.temperature import Temperature


class TestTemperature(unittest.TestCase):
    """Тести класу Temperature."""

    def test_fahrenheit_read(self):
        """Читання °F."""
        self.assertAlmostEqual(Temperature(100).fahrenheit, 212)

    def test_fahrenheit_write(self):
        """Запис °F змінює °C."""
        t = Temperature()
        t.fahrenheit = 212
        self.assertAlmostEqual(t.celsius, 100)

    def test_absolute_zero_boundary(self):
        """Абсолютний нуль допустимий."""
        self.assertEqual(Temperature(-273.15).celsius, -273.15)

    def test_below_absolute_zero(self):
        """Нижче абсолютного нуля — помилка (у °C і °F)."""
        t = Temperature()
        with self.assertRaises(ValueError):
            t.celsius = -300
        with self.assertRaises(ValueError):
            t.fahrenheit = -500
        self.assertEqual(t.celsius, 0)


if __name__ == "__main__":
    unittest.main()
