"""Задача 13.5: патерн Decorator."""
from abc import ABC, abstractmethod


class Beverage(ABC):
    """Напій."""

    @abstractmethod
    def description(self):
        """Опис напою."""

    @abstractmethod
    def cost(self):
        """Ціна напою."""


class Espresso(Beverage):
    """Еспресо."""

    def description(self):
        """Опис."""
        return "Еспресо"

    def cost(self):
        """Ціна."""
        return 50


class Tea(Beverage):
    """Чай."""

    def description(self):
        """Опис."""
        return "Чай"

    def cost(self):
        """Ціна."""
        return 30


class Addition(Beverage):
    """Decorator: обгортає напій і доповнює опис та ціну."""

    NAME, PRICE = "добавка", 0

    def __init__(self, inner):
        """Обгортає інший напій (або інший декоратор)."""
        self._inner = inner

    def description(self):
        """Опис напою з добавкою."""
        return f"{self._inner.description()}, {self.NAME}"

    def cost(self):
        """Ціна з добавкою."""
        return self._inner.cost() + self.PRICE


class Milk(Addition):
    """Молоко."""

    NAME, PRICE = "молоко", 10


class Sugar(Addition):
    """Цукор."""

    NAME, PRICE = "цукор", 5


class Caramel(Addition):
    """Карамель."""

    NAME, PRICE = "карамель", 15


def demo():
    """Показує довільний порядок і подвійний цукор."""
    drink = Sugar(Sugar(Milk(Espresso())))
    print(drink.description(), drink.cost())


if __name__ == "__main__":
    demo()
