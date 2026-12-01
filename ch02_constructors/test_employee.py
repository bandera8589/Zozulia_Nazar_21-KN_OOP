"""Тести до задачі 2.1."""
import unittest

from ch02_constructors.employee import Employee


class TestEmployee(unittest.TestCase):
    """Тести класу Employee."""

    def test_default_salary(self):
        """Зарплата за замовчуванням — 10000."""
        self.assertEqual(Employee("A").salary, 10000)

    def test_count(self):
        """Лічильник збільшується з кожним об'єктом."""
        before = Employee.count
        Employee("A")
        Employee("B")
        self.assertEqual(Employee.count, before + 2)

    def test_raise_salary(self):
        """Підвищення на відсотки; 0 % нічого не змінює."""
        e = Employee("A", 1000)
        e.raise_salary(0)
        self.assertEqual(e.salary, 1000)
        e.raise_salary(50)
        self.assertEqual(e.salary, 1500)

    def test_invalid(self):
        """Від'ємні значення відхиляються."""
        with self.assertRaises(ValueError):
            Employee("A", -1)
        with self.assertRaises(ValueError):
            Employee("A").raise_salary(-5)


if __name__ == "__main__":
    unittest.main()
