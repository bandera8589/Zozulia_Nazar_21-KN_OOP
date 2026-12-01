"""Тести до задачі 11.9."""
import unittest

from ch11_uml_solid.payroll import (
    STRATEGIES, Employee, Payroll, SalaryStrategy)
from ch11_uml_solid.payroll_io import (
    MemoryEmployeeRepository, PayslipFormatter)


class TestPayroll(unittest.TestCase):
    """Тести розрахунку зарплати."""

    def setUp(self):
        """Готує сервіс із підставним репозиторієм."""
        self.repo = MemoryEmployeeRepository()
        self.payroll = Payroll(STRATEGIES, self.repo, PayslipFormatter())

    def test_behavior_per_position(self):
        """Зарплата за посадами збігається зі старими формулами."""
        expected = {"manager": 15000, "developer": 13000, "intern": 5000}
        for position, salary in expected.items():
            text = self.payroll.run(Employee("А", position, 10000))
            self.assertEqual(text, f"А ({position}): {salary:.2f} грн")

    def test_employee_saved(self):
        """Працівник зберігається через репозиторій."""
        e = Employee("А", "intern", 100)
        self.payroll.run(e)
        self.assertEqual(self.repo.saved, [e])

    def test_extension_without_changes(self):
        """Нова посада додається без змін Payroll."""
        class DesignerSalary(SalaryStrategy):
            """Дизайнер: ставка × 1.2."""

            def calc(self, base):
                """Розрахунок для дизайнера."""
                return base * 1.2
        payroll = Payroll({**STRATEGIES, "designer": DesignerSalary()},
                          self.repo, PayslipFormatter())
        text = payroll.run(Employee("Б", "designer", 10000))
        self.assertIn("12000.00", text)

    def test_unknown_position(self):
        """Невідома посада: помилка, працівник не зберігається."""
        with self.assertRaises(ValueError):
            self.payroll.run(Employee("А", "ceo", 1))
        self.assertEqual(self.repo.saved, [])


if __name__ == "__main__":
    unittest.main()
