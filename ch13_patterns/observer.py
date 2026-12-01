"""Задача 13.7: патерн Observer."""
from abc import ABC, abstractmethod


class Observer(ABC):
    """Підписник на зміни ціни."""

    @abstractmethod
    def update(self, symbol, price):
        """Викликається при зміні ціни."""


class Stock:
    """Subject: акція, що сповіщає підписників про зміну ціни."""

    def __init__(self, symbol, price):
        """Створює акцію."""
        self.symbol = symbol
        self._price = price
        self._observers = []

    @property
    def price(self):
        """Поточна ціна."""
        return self._price

    @price.setter
    def price(self, value):
        """Встановлює ціну й сповіщає підписників."""
        if value <= 0:
            raise ValueError("Ціна має бути додатною")
        self._price = value
        for observer in list(self._observers):
            observer.update(self.symbol, value)

    def attach(self, observer):
        """Підписує спостерігача."""
        self._observers.append(observer)

    def detach(self, observer):
        """Відписує спостерігача (ValueError, якщо не підписаний)."""
        self._observers.remove(observer)


class PriceLogger(Observer):
    """Пише історію цін."""

    def __init__(self):
        """Створює порожню історію."""
        self.history = []

    def update(self, symbol, price):
        """Запам'ятовує ціну."""
        self.history.append((symbol, price))


class AlertObserver(Observer):
    """Повідомляє, коли ціна перевищує поріг."""

    def __init__(self, threshold):
        """Створює спостерігача з порогом."""
        self.threshold = threshold
        self.alerts = []

    def update(self, symbol, price):
        """Додає сповіщення при перевищенні порога."""
        if price > self.threshold:
            self.alerts.append(f"{symbol}: {price} > {self.threshold}")


def demo():
    """Показує підписників."""
    stock, logger, alert = Stock("ABC", 100), PriceLogger(), AlertObserver(120)
    stock.attach(logger)
    stock.attach(alert)
    stock.price = 110
    stock.price = 130
    print(logger.history, alert.alerts)


if __name__ == "__main__":
    demo()
