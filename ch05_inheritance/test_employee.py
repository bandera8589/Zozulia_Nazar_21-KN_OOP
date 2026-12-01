"""Тести до задачі 5.3."""
import unittest

from ch05_inheritance.employee import (
    Developer, Employee, Manager, total_payroll)


class TestEmployee(unittest.TestCase):
    """Тести ієрархії Employee."""

    def test_pay(self):
        """Виплати різних типів працівників."""
        self.assertEqual(Employee("a", 100).pay(), 100)
        self.assertEqual(Manager("a", 100, 50).pay(), 150)
        self.assertEqual(Developer("a", 100, 2).pay(), 2100)

    def test_total_payroll(self):
        """Сума по змішаному списку; порожній список дає 0."""
        staff = [Employee("a", 100), Manager("b", 100, 50)]
        self.assertEqual(total_payroll(staff), 250)
        self.assertEqual(total_payroll([]), 0)

    def test_isinstance(self):
        """Нащадки є працівниками."""
        self.assertIsInstance(Manager("a", 1, 1), Employee)
        self.assertNotIsInstance(Manager("a", 1, 1), Developer)

    def test_invalid(self):
        """Некоректні дані."""
        with self.assertRaises(ValueError):
            Employee("a", -1)
        with self.assertRaises(ValueError):
            Developer("a", 1, 0)


if __name__ == "__main__":
    unittest.main()
