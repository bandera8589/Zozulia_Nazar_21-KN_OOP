"""Задача 9.1: ієрархія банківських помилок."""


class BankError(Exception):
    """Базова помилка банківських операцій."""


class InsufficientFundsError(BankError):
    """Недостатньо коштів на рахунку."""

    def __init__(self, balance, needed):
        """Зберігає баланс і потрібну суму як атрибути."""
        super().__init__(f"Баланс {balance}, потрібно {needed}")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Операція над закритим рахунком."""


class Account:
    """Банківський рахунок."""

    def __init__(self, balance=0):
        """Створює відкритий рахунок."""
        self.balance = balance
        self.closed = False

    def _check_open(self):
        """Кидає помилку, якщо рахунок закрито."""
        if self.closed:
            raise AccountClosedError("Рахунок закрито")

    def deposit(self, amount):
        """Поповнює рахунок."""
        self._check_open()
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        self.balance += amount

    def withdraw(self, amount):
        """Знімає кошти."""
        self._check_open()
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount

    def close(self):
        """Закриває рахунок."""
        self._check_open()
        self.closed = True


def demo():
    """Показує, що except BankError ловить усі помилки."""
    acc = Account(100)
    for action in (lambda: acc.withdraw(500), acc.close, acc.close):
        try:
            action()
        except BankError as error:
            print(type(error).__name__, "-", error)


if __name__ == "__main__":
    demo()
