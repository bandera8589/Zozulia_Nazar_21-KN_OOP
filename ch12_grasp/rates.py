"""Задача 12.9: Protected Variations."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


class RateProvider(ABC):
    """Стабільний інтерфейс, що ховає змінні джерела курсів."""

    @abstractmethod
    def rate(self, source, target):
        """Курс перерахунку з source у target."""


class FixedRates(RateProvider):
    """Фіксовані курси зі словника {(з, у): курс}."""

    def __init__(self, rates):
        """Створює провайдера."""
        self._rates = dict(rates)

    def rate(self, source, target):
        """Курс; невідома пара — ValueError."""
        if source == target:
            return 1.0
        if (source, target) not in self._rates:
            raise ValueError(f"Немає курсу {source}→{target}")
        return self._rates[(source, target)]


class CachedRates(RateProvider):
    """Обгортка з кешем; рахує звернення до джерела."""

    def __init__(self, source):
        """Обгортає інший RateProvider."""
        self._source = source
        self._cache = {}
        self.source_calls = 0

    def rate(self, source, target):
        """Курс із кешу або з джерела."""
        key = (source, target)
        if key not in self._cache:
            self.source_calls += 1
            self._cache[key] = self._source.rate(source, target)
        return self._cache[key]


@dataclass(frozen=True)
class Money:
    """Сума в валюті. convert() залежить лише від RateProvider
    (Protected Variations): зміна джерела курсів її не торкається."""

    amount: float
    currency: str

    def convert(self, to, provider):
        """Повертає нову суму в валюті to."""
        return Money(self.amount * provider.rate(self.currency, to), to)


def demo():
    """Показує підміну провайдера."""
    fixed = FixedRates({("USD", "UAH"): 40.0})
    cached = CachedRates(fixed)
    usd = Money(10, "USD")
    print(usd.convert("UAH", fixed), usd.convert("UAH", cached))


if __name__ == "__main__":
    demo()
