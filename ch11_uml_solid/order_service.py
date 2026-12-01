"""Задача 11.8 (D): залежності від абстракцій, а не від деталей."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    """Замовлення."""

    id: int
    amount: float


class OrderRepository(ABC):
    """Абстракція сховища замовлень."""

    @abstractmethod
    def save(self, order):
        """Зберігає замовлення."""


class Notifier(ABC):
    """Абстракція сповіщувача."""

    @abstractmethod
    def send(self, message):
        """Надсилає повідомлення."""


class InMemoryRepository(OrderRepository):
    """Сховище в пам'яті (для тестів і демо)."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.orders = []

    def save(self, order):
        """Зберігає замовлення в списку."""
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Підставний сповіщувач: запам'ятовує повідомлення."""

    def __init__(self):
        """Створює порожній журнал."""
        self.messages = []

    def send(self, message):
        """Записує повідомлення."""
        self.messages.append(message)


class OrderService:
    """Сервіс замовлень: залежності приходять ззовні."""

    def __init__(self, repository, notifier):
        """Приймає репозиторій і сповіщувач."""
        self._repository = repository
        self._notifier = notifier

    def place(self, order):
        """Зберігає замовлення й сповіщає (лише після збереження)."""
        if order.amount <= 0:
            raise ValueError("Сума замовлення має бути додатною")
        self._repository.save(order)
        self._notifier.send(f"Замовлення {order.id} прийнято")


def demo():
    """Показує сервіс із підставними залежностями."""
    repo, notifier = InMemoryRepository(), FakeNotifier()
    OrderService(repo, notifier).place(Order(1, 250))
    print(repo.orders, notifier.messages)


if __name__ == "__main__":
    demo()
