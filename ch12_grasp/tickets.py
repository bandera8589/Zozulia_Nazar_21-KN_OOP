"""Задача 12.6: Polymorphism."""
from abc import ABC, abstractmethod


class Ticket(ABC):
    """Квиток; ціну визначає конкретний тип."""

    @abstractmethod
    def price(self, base):
        """Ціна квитка при базовій ціні base."""


class Adult(Ticket):
    """Дорослий: повна ціна."""

    def price(self, base):
        """100 % від базової."""
        return base


class Child(Ticket):
    """Дитина: 50 %."""

    def price(self, base):
        """50 % від базової."""
        return base * 0.5


class Senior(Ticket):
    """Пенсіонер: 70 %."""

    def price(self, base):
        """70 % від базової."""
        return base * 0.7


def total(tickets, base):
    """GRASP — Polymorphism: сума без жодного if по типу квитка;
    нові типи додаються без змін цієї функції."""
    if base < 0:
        raise ValueError("Базова ціна не може бути від'ємною")
    return sum(ticket.price(base) for ticket in tickets)


def demo():
    """Показує суму змішаних квитків."""
    print(total([Adult(), Child(), Senior()], 100))


if __name__ == "__main__":
    demo()
