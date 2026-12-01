"""Тести до задачі 5.5."""
import unittest

from ch05_inheritance.account import (
    Account, CheckingAccount, SavingsAccount)


class TestAccount(unittest.TestCase):
    """Тести ієрархії Account."""

    def test_savings_interest(self):
        """Нарахування відсотків."""
        s = SavingsAccount(1000, 10)
        s.add_interest()
        self.assertAlmostEqual(s.balance, 1100)

    def test_checking_overdraft(self):
        """Овердрафт: до ліміту можна, далі — ні."""
        c = CheckingAccount(100, 50)
        c.withdraw(150)
        self.assertEqual(c.balance, -50)
        with self.assertRaises(ValueError):
            c.withdraw(1)

    def test_base_withdraw_limit(self):
        """Базовий рахунок не дозволяє мінус."""
        a = Account(100)
        a.withdraw(100)
        with self.assertRaises(ValueError):
            a.withdraw(1)

    def test_isinstance(self):
        """Типи нащадків."""
        self.assertIsInstance(SavingsAccount(1, 1), Account)
        self.assertNotIsInstance(SavingsAccount(1, 1), CheckingAccount)

    def test_invalid(self):
        """Некоректні параметри."""
        with self.assertRaises(ValueError):
            SavingsAccount(1, -1)
        with self.assertRaises(ValueError):
            CheckingAccount(-1, 0)


if __name__ == "__main__":
    unittest.main()
