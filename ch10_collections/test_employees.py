"""Тести до задачі 10.9."""
import unittest

from ch10_collections.employees import (
    Employee, dept_totals, group_by, sort_employees, top_n)


class TestEmployees(unittest.TestCase):
    """Тести функцій над працівниками."""

    def setUp(self):
        """Готує список працівників."""
        self.a = Employee("А", "IT", 100)
        self.b = Employee("Б", "HR", 70)
        self.c = Employee("В", "IT", 120)
        self.staff = [self.a, self.b, self.c]

    def test_sort(self):
        """Відділ за зростанням, зарплата за спаданням."""
        self.assertEqual(sort_employees(self.staff), [self.b, self.c, self.a])

    def test_group_by(self):
        """Групування за відділом."""
        groups = group_by(self.staff, lambda e: e.dept)
        self.assertEqual(groups, {"IT": [self.a, self.c], "HR": [self.b]})

    def test_top_n(self):
        """Найвищі зарплати; n більше за довжину; n = 0."""
        self.assertEqual(top_n(self.staff, 2), [self.c, self.a])
        self.assertEqual(len(top_n(self.staff, 10)), 3)
        self.assertEqual(top_n(self.staff, 0), [])

    def test_dept_totals(self):
        """Сума по відділах."""
        self.assertEqual(dept_totals(self.staff), {"IT": 220, "HR": 70})

    def test_empty(self):
        """Порожній список."""
        self.assertEqual((sort_employees([]), dept_totals([]),
                          group_by([], str), top_n([], 3)), ([], {}, {}, []))


if __name__ == "__main__":
    unittest.main()
