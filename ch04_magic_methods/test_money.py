"""Тести до задачі 4.9."""
import unittest

from ch04_magic_methods.money import Money


class TestMoney(unittest.TestCase):
    """Тести класу Money."""

    def test_add_sub_mul(self):
        """Додавання, віднімання, множення на число."""
        a, b = Money(1000), Money(250)
        self.assertEqual(a + b, Money(1250))
        self.assertEqual(a - b, Money(750))
        self.assertEqual(a * 1.5, Money(1500))
        self.assertEqual(2 * b, Money(500))

    def test_different_currency(self):
        """Різні валюти: додавання й порівняння — ValueError."""
        usd = Money(100, "USD")
        with self.assertRaises(ValueError):
            Money(100) + usd
        with self.assertRaises(ValueError):
            Money(100) < usd
        self.assertNotEqual(Money(100), usd)

    def test_comparison_and_bool(self):
        """Порівняння та bool."""
        self.assertTrue(Money(100) < Money(200))
        self.assertTrue(Money(200) >= Money(200))
        self.assertFalse(Money(0))
        self.assertTrue(Money(1))

    def test_sum_of_list(self):
        """sum() працює завдяки __radd__ із 0."""
        total = sum([Money(100), Money(250), Money(50)])
        self.assertEqual(total, Money(400))
        self.assertEqual(sum([]), 0)

    def test_str(self):
        """Формат виводу, зокрема нуль, копійки <10 та від'ємні."""
        self.assertEqual(str(Money(1250)), "12.50 UAH")
        self.assertEqual(str(Money(5, "USD")), "0.05 USD")
        self.assertEqual(str(Money(-150)), "-1.50 UAH")

    def test_invalid(self):
        """Дробові копійки й несумісні типи."""
        with self.assertRaises(ValueError):
            Money(1.5)
        with self.assertRaises(TypeError):
            Money(1) + 1


if __name__ == "__main__":
    unittest.main()
