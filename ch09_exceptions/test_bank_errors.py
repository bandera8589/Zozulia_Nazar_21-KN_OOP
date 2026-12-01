"""Тести до задачі 9.1."""
import unittest

from ch09_exceptions.bank_errors import (
    Account, AccountClosedError, BankError, InsufficientFundsError)


class TestBankErrors(unittest.TestCase):
    """Тести помилок рахунку."""

    def test_insufficient_funds_attributes(self):
        """Дані про помилку доступні як атрибути."""
        acc = Account(100)
        with self.assertRaises(InsufficientFundsError) as ctx:
            acc.withdraw(150)
        self.assertEqual((ctx.exception.balance, ctx.exception.needed),
                         (100, 150))
        self.assertEqual(acc.balance, 100)

    def test_closed_account(self):
        """Усі операції над закритим рахунком — AccountClosedError."""
        acc = Account(10)
        acc.close()
        for action in (lambda: acc.deposit(1), lambda: acc.withdraw(1),
                       acc.close):
            with self.assertRaises(AccountClosedError):
                action()

    def test_base_catches_all(self):
        """except BankError ловить обидва нащадки."""
        self.assertTrue(issubclass(InsufficientFundsError, BankError))
        self.assertTrue(issubclass(AccountClosedError, BankError))
        with self.assertRaises(BankError):
            Account(0).withdraw(1)

    def test_withdraw_exact_balance(self):
        """Граничний випадок: зняти весь баланс можна."""
        acc = Account(50)
        acc.withdraw(50)
        self.assertEqual(acc.balance, 0)

    def test_invalid_amount(self):
        """Недодатна сума — ValueError, а не BankError."""
        with self.assertRaises(ValueError):
            Account(10).deposit(0)


if __name__ == "__main__":
    unittest.main()
