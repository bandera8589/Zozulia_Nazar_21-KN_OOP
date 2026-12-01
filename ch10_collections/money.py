"""Задача 10.2: незмінний dataclass."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Сума в певній валюті; об'єкт незмінний і хешований."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Перевіряє дані при створенні."""
        if self.amount < 0:
            raise ValueError("Сума не може бути від'ємною")
        if not self.currency:
            raise ValueError("Потрібна валюта")

    def add(self, other):
        """Повертає нову суму; валюти мають збігатися."""
        if self.currency != other.currency:
            raise ValueError("Різні валюти")
        return Money(self.amount + other.amount, self.currency)


def demo():
    """Показує хешованість і незмінність."""
    a, b = Money(10), Money(5)
    print(a.add(b), {a, Money(10)}, {a: "ключ"}[Money(10)])
    try:
        a.amount = 1
    except AttributeError as error:
        print(type(error).__name__)


if __name__ == "__main__":
    demo()
