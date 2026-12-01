"""Задача 12.10: кінотеатр — таблиця відповідальностей.

| Відповідальність               | Клас               | Принцип GRASP        |
|--------------------------------|--------------------|----------------------|
| Знати місця та зайнятість      | Session            | Information Expert   |
| Створити бронювання            | Session            | Creator              |
| Рахувати ціну місця            | PriceRule          | Polymorphism         |
| Не залежати від способу ціни   | Session, PriceRule | Protected Variations |
| Зберігати бронювання           | BookingRepository  | Pure Fabrication     |
| Прийняти запит, дати відповідь | BookingController  | Controller           |
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass


class SeatError(Exception):
    """Місце неіснуюче або зайняте."""


@dataclass(frozen=True)
class Booking:
    """Бронювання (лише дані)."""

    title: str
    seat: str
    price: float


class PriceRule(ABC):
    """Правило ціни місця."""

    @abstractmethod
    def price(self, base):
        """Ціна при базовій ціні base."""


class Standard(PriceRule):
    """Стандартна ціна."""

    def price(self, base):
        """Базова ціна."""
        return base


class Vip(PriceRule):
    """VIP: ×1.5."""

    def price(self, base):
        """Півтори базової ціни."""
        return base * 1.5


class Session:
    """Сеанс: місця, ціна та власне бронювання (Creator)."""

    def __init__(self, title, seats, base_price):
        """Створює сеанс із вільними місцями."""
        self.title = title
        self.base_price = base_price
        self._free = set(seats)
        self._all = frozenset(self._free)

    def book(self, seat, rule):
        """Бронює місце за правилом ціни; повертає Booking."""
        if seat not in self._all:
            raise SeatError(f"Місця {seat} не існує")
        if seat not in self._free:
            raise SeatError(f"Місце {seat} зайняте")
        self._free.remove(seat)
        return Booking(self.title, seat, rule.price(self.base_price))
