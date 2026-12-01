"""«Магазин» — знижки (Strategy) і пакування (Decorator)."""
from abc import ABC, abstractmethod


class Discount(ABC):
    """Strategy: спосіб розрахунку підсумкової суми."""

    @abstractmethod
    def apply(self, amount):
        """Повертає суму після застосування знижки."""


class NoDiscount(Discount):
    """Без знижки."""

    def apply(self, amount):
        """Сума без змін."""
        return amount


class PercentDiscount(Discount):
    """Знижка у відсотках."""

    def __init__(self, percent):
        """Створює знижку 0..100 %."""
        if not 0 <= percent <= 100:
            raise ValueError("Знижка має бути від 0 до 100")
        self.percent = percent

    def apply(self, amount):
        """Зменшує суму на відсоток."""
        return round(amount * (100 - self.percent) / 100, 2)


class GiftWrap(Discount):
    """Decorator: додає вартість пакування до результату іншої стратегії."""

    def __init__(self, inner, fee=20):
        """Обгортає стратегію; fee — вартість пакування."""
        self._inner = inner
        self.fee = fee

    def apply(self, amount):
        """Результат внутрішньої стратегії плюс пакування."""
        return self._inner.apply(amount) + self.fee
