"""Задача 11.5 (O): знижки як стратегії."""
from abc import ABC, abstractmethod


class Discount(ABC):
    """Стратегія знижки."""

    @abstractmethod
    def apply(self, amount):
        """Повертає суму після знижки."""


class RegularDiscount(Discount):
    """Звичайний клієнт: без знижки."""

    def apply(self, amount):
        """Сума без змін."""
        return amount


class VipDiscount(Discount):
    """VIP: 20 %."""

    def apply(self, amount):
        """Мінус 20 %."""
        return amount * 0.8


class StudentDiscount(Discount):
    """Студент: 10 %."""

    def apply(self, amount):
        """Мінус 10 %."""
        return amount * 0.9


def price(discount, amount):
    """Ціна з урахуванням стратегії; нові види знижок додаються
    новими класами без змін цієї функції."""
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    return discount.apply(amount)


def demo():
    """Показує ціни для різних клієнтів."""
    for discount in (RegularDiscount(), VipDiscount(), StudentDiscount()):
        print(type(discount).__name__, price(discount, 100))


if __name__ == "__main__":
    demo()
