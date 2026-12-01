"""Тести до задачі 3.6."""
import unittest

from ch03_encapsulation.thermostat import Thermostat


class TestThermostat(unittest.TestCase):
    """Тести класу Thermostat."""

    def test_normal_value(self):
        """Значення всередині діапазону зберігається."""
        t = Thermostat(10, 30)
        t.target = 22
        self.assertEqual(t.target, 22)

    def test_clamped(self):
        """Значення поза діапазоном обмежується, помилки немає."""
        t = Thermostat(10, 30)
        t.target = 100
        self.assertEqual(t.target, 30)
        t.target = -5
        self.assertEqual(t.target, 10)

    def test_heating_needed(self):
        """Опалення потрібне, лише якщо холодніше за ціль."""
        t = Thermostat(10, 30)
        t.target = 20
        self.assertTrue(t.heating_needed(19))
        self.assertFalse(t.heating_needed(20))

    def test_invalid_range(self):
        """Некоректний діапазон відхиляється."""
        with self.assertRaises(ValueError):
            Thermostat(30, 10)


if __name__ == "__main__":
    unittest.main()
