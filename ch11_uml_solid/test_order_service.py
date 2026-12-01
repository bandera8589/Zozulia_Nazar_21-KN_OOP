"""Тести до задачі 11.8."""
import unittest

from ch11_uml_solid.order_service import (
    FakeNotifier, InMemoryRepository, Order, OrderRepository, OrderService)


class FailingRepository(OrderRepository):
    """Репозиторій, що завжди падає."""

    def save(self, order):
        """Імітує збій сховища."""
        raise IOError("сховище недоступне")


class TestOrderService(unittest.TestCase):
    """Тести сервісу на фейках."""

    def test_place_saves_and_notifies(self):
        """Замовлення зберігається, сповіщення надсилається."""
        repo, notifier = InMemoryRepository(), FakeNotifier()
        OrderService(repo, notifier).place(Order(1, 100))
        self.assertEqual(repo.orders, [Order(1, 100)])
        self.assertEqual(notifier.messages, ["Замовлення 1 прийнято"])

    def test_no_notification_when_save_fails(self):
        """Якщо збереження впало, сповіщення не надсилається."""
        notifier = FakeNotifier()
        with self.assertRaises(IOError):
            OrderService(FailingRepository(), notifier).place(Order(1, 100))
        self.assertEqual(notifier.messages, [])

    def test_invalid_amount(self):
        """Нульова й від'ємна суми відхиляються до збереження."""
        repo = InMemoryRepository()
        service = OrderService(repo, FakeNotifier())
        for bad in (0, -5):
            with self.assertRaises(ValueError):
                service.place(Order(1, bad))
        self.assertEqual(repo.orders, [])


if __name__ == "__main__":
    unittest.main()
