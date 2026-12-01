"""Задача 3.1: банківський рахунок."""


class BankAccount:
    """Рахунок: власник і баланс (баланс — лише для читання)."""

    def __init__(self, owner, balance=0):
        """Створює рахунок із початковим балансом."""
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self.owner = owner
        self._balance = balance
        self._history = []

    @property
    def balance(self):
        """Поточний баланс (лише читання)."""
        return self._balance

    def deposit(self, amount):
        """Поповнює рахунок."""
        self._check_amount(amount)
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount):
        """Знімає кошти; баланс не може стати від'ємним."""
        self._check_amount(amount)
        if amount > self._balance:
            raise ValueError("Недостатньо коштів")
        self._balance -= amount
        self._history.append(("withdraw", amount))

    def history(self):
        """Повертає копію списку операцій."""
        return list(self._history)

    @staticmethod
    def _check_amount(amount):
        """Сума операції має бути додатною."""
        if amount <= 0:
            raise ValueError("Сума має бути додатною")


def demo():
    """Показує захист балансу та історії."""
    acc = BankAccount("Іван", 100)
    acc.deposit(50)
    acc.withdraw(30)
    acc.history().clear()
    print(acc.balance, acc.history())


if __name__ == "__main__":
    demo()
