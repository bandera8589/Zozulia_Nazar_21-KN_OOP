"""Тести до задачі 2.3."""
import unittest

from ch02_constructors.date_utils import Date


class TestDate(unittest.TestCase):
    """Тести класу Date."""

    def test_from_string(self):
        """Розбір рядка."""
        d = Date.from_string("2024-03-15")
        self.assertEqual((d.year, d.month, d.day), (2024, 3, 15))

    def test_leap_years(self):
        """Високосні роки: 2000 — так, 1900 — ні, 2024 — так."""
        self.assertTrue(Date.is_leap(2000))
        self.assertFalse(Date.is_leap(1900))
        self.assertTrue(Date.is_leap(2024))

    def test_days_in_february(self):
        """Лютий у звичайний і високосний рік."""
        self.assertEqual(Date(2023, 2, 1).days_in_month(), 28)
        self.assertEqual(Date(2024, 2, 29).days_in_month(), 29)

    def test_invalid(self):
        """Некоректні дати відхиляються."""
        for args in ((2023, 2, 29), (2023, 13, 1), (2023, 4, 31)):
            with self.assertRaises(ValueError):
                Date(*args)
        with self.assertRaises(ValueError):
            Date.from_string("2023/01/01")


if __name__ == "__main__":
    unittest.main()
