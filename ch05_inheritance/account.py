"""Задача 5.5: рахунки різних типів."""


class Account:
    """Базовий рахунок."""

    def __init__(self, balance=0):
        """Створює рахунок з невід'ємним балансом."""
        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")
        self.balance = balance

    def withdraw(self, amount):
        """Знімає кошти; не більше балансу."""
        if amount <= 0 or amount > self.balance:
            raise ValueError("Некоректна сума або недостатньо коштів")
        self.balance -= amount


class SavingsAccount(Account):
    """Накопичувальний рахунок із відсотком."""

    def __init__(self, balance, rate):
        """Створює рахунок; rate — відсоток нарахування."""
        super().__init__(balance)
        if rate < 0:
            raise ValueError("Відсоток не може бути від'ємним")
        self.rate = rate

    def add_interest(self):
        """Нараховує відсоток на баланс."""
        self.balance += self.balance * self.rate / 100


class CheckingAccount(Account):
    """Поточний рахунок з овердрафтом."""

    def __init__(self, balance, overdraft):
        """Створює рахунок; overdraft — допустимий мінус."""
        super().__init__(balance)
        if overdraft < 0:
            raise ValueError("Овердрафт не може бути від'ємним")
        self.overdraft = overdraft

    def withdraw(self, amount):
        """Знімає кошти з урахуванням овердрафту."""
        if amount <= 0 or amount > self.balance + self.overdraft:
            raise ValueError("Перевищено ліміт овердрафту")
        self.balance -= amount


def demo():
    """Показує різну поведінку withdraw()."""
    s, c = SavingsAccount(1000, 10), CheckingAccount(100, 50)
    s.add_interest()
    c.withdraw(130)
    print(s.balance, c.balance)


if __name__ == "__main__":
    demo()
