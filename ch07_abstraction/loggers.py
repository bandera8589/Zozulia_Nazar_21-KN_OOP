"""Задача 7.7: інтерфейс Logger і сервіс замовлень."""
import sys
from abc import ABC, abstractmethod


class Logger(ABC):
    """Інтерфейс логера."""

    @abstractmethod
    def log(self, level, msg):
        """Записує повідомлення рівня level."""


class ListLogger(Logger):
    """Зберігає записи в списку."""

    def __init__(self):
        """Створює порожній журнал."""
        self.records = []

    def log(self, level, msg):
        """Додає запис (рівень, текст)."""
        self.records.append((level, msg))


class StreamLogger(Logger):
    """Пише в потік (за замовчуванням stdout)."""

    def __init__(self, stream=None):
        """Створює логер для потоку."""
        self._stream = stream or sys.stdout

    def log(self, level, msg):
        """Пише рядок «[РІВЕНЬ] текст»."""
        self._stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Нічого не робить."""

    def log(self, level, msg):
        """Ігнорує повідомлення."""


class OrderService:
    """Сервіс замовлень, залежний від абстракції Logger."""

    def __init__(self, logger):
        """Приймає логер ззовні."""
        self._logger = logger

    def place(self, order_id, amount):
        """Оформлює замовлення; некоректна сума — ValueError."""
        if amount <= 0:
            self._logger.log("ERROR", f"Замовлення {order_id}: сума {amount}")
            raise ValueError("Сума має бути додатною")
        self._logger.log("INFO", f"Замовлення {order_id} на {amount} ок")


def demo():
    """Показує сервіс із різними логерами."""
    OrderService(StreamLogger()).place(1, 100)
    OrderService(NullLogger()).place(2, 50)
    log = ListLogger()
    try:
        OrderService(log).place(3, -5)
    except ValueError:
        print(log.records)


if __name__ == "__main__":
    demo()
