"""Тести до задачі 11.5."""
import unittest

from ch11_uml_solid.employee_discount import EmployeeDiscount
from ch11_uml_solid.pricing import (
    Discount, RegularDiscount, StudentDiscount, VipDiscount, price)


class TestPricing(unittest.TestCase):
    """Тести знижок."""

    def test_behavior_preserved(self):
        """Поведінка збігається зі старою функцією price(kind, amount)."""
        self.assertEqual(price(RegularDiscount(), 100), 100)
        self.assertAlmostEqual(price(VipDiscount(), 100), 80)
        self.assertAlmostEqual(price(StudentDiscount(), 100), 90)

    def test_extension_without_changes(self):
        """Нова знижка працює через ту саму price()."""
        self.assertAlmostEqual(price(EmployeeDiscount(), 100), 70)

    def test_custom_discount_in_test(self):
        """Будь-який нащадок Discount підходить."""
        class Half(Discount):
            """Знижка 50 %."""

            def apply(self, amount):
                """Мінус 50 %."""
                return amount / 2
        self.assertEqual(price(Half(), 10), 5)

    def test_zero_and_negative(self):
        """Нуль допустимий, від'ємна сума — ValueError."""
        self.assertEqual(price(VipDiscount(), 0), 0)
        with self.assertRaises(ValueError):
            price(VipDiscount(), -1)


if __name__ == "__main__":
    unittest.main()
