"""Тести до задачі 2.7."""
import unittest

from ch02_constructors.money import Money


class TestMoney(unittest.TestCase):
    """Тести класу Money."""

    def test_from_float_and_string(self):
        """Обидва альтернативні конструктори дають копійки."""
        self.assertEqual(Money.from_float(12.5).kopecks, 1250)
        self.assertEqual(Money.from_string("12.50").kopecks, 1250)

    def test_str_format(self):
        """Формат виводу, зокрема нуль і копійки менше десяти."""
        self.assertEqual(str(Money(1250)), "12.50 грн")
        self.assertEqual(str(Money(5)), "0.05 грн")
        self.assertEqual(str(Money(0)), "0.00 грн")

    def test_to_float(self):
        """Перетворення у гривні."""
        self.assertEqual(Money(1999).to_float(), 19.99)

    def test_invalid(self):
        """Некоректні значення відхиляються."""
        for bad in (-1, 1.5, "10"):
            with self.assertRaises(ValueError):
                Money(bad)
        with self.assertRaises(ValueError):
            Money.from_string("abc")


if __name__ == "__main__":
    unittest.main()
