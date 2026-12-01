"""Тести до задачі 3.1."""
import unittest

from ch03_encapsulation.bank_account import BankAccount


class TestBankAccount(unittest.TestCase):
    """Тести класу BankAccount."""

    def test_deposit_withdraw(self):
        """Звичайний випадок."""
        acc = BankAccount("A", 100)
        acc.deposit(50)
        acc.withdraw(30)
        self.assertEqual(acc.balance, 120)

    def test_withdraw_all_allowed_more_not(self):
        """Зняти весь баланс можна, більше — ні."""
        acc = BankAccount("A", 100)
        acc.withdraw(100)
        self.assertEqual(acc.balance, 0)
        with self.assertRaises(ValueError):
            acc.withdraw(1)

    def test_balance_read_only(self):
        """Баланс не можна змінити напряму."""
        with self.assertRaises(AttributeError):
            BankAccount("A").balance = 10

    def test_history_is_copy(self):
        """Зміна поверненої історії не впливає на рахунок."""
        acc = BankAccount("A")
        acc.deposit(10)
        acc.history().clear()
        self.assertEqual(acc.history(), [("deposit", 10)])

    def test_invalid_amount(self):
        """Нульова та від'ємна суми відхиляються."""
        with self.assertRaises(ValueError):
            BankAccount("A").deposit(0)


if __name__ == "__main__":
    unittest.main()
