"""Тести до задачі 13.9 (State)."""
import unittest

from ch13_patterns.order_context import Order
from ch13_patterns.order_state import InvalidTransition, Paid, State


class TestOrderState(unittest.TestCase):
    """Тести станів замовлення."""

    def test_happy_path(self):
        """New → Paid → Shipped → Delivered."""
        order = Order()
        names = []
        for action in (order.pay, order.ship, order.deliver):
            action()
            names.append(order.state_name)
        self.assertEqual(names, ["Paid", "Shipped", "Delivered"])

    def test_cancel_allowed_from_new_and_paid(self):
        """Скасувати можна з New і Paid."""
        new = Order()
        new.cancel()
        paid = Order()
        paid.pay()
        paid.cancel()
        self.assertEqual((new.state_name, paid.state_name),
                         ("Cancelled", "Cancelled"))

    def test_cancel_forbidden_later(self):
        """Після відправлення скасувати не можна."""
        order = Order()
        order.pay()
        order.ship()
        with self.assertRaises(InvalidTransition):
            order.cancel()
        self.assertEqual(order.state_name, "Shipped")

    def test_invalid_order_of_actions(self):
        """Порушення послідовності й кінцеві стани."""
        order = Order()
        for action in (order.ship, order.deliver):
            with self.assertRaises(InvalidTransition):
                action()
        order.cancel()
        with self.assertRaises(InvalidTransition):
            order.pay()

    def test_extension_new_state(self):
        """Новий стан без змін існуючих класів."""
        class OnHold(State):
            """Замовлення призупинене."""

            name = "OnHold"

            def pay(self):
                """Після призупинення можна оплатити."""
                return Paid()
        order = Order(OnHold())
        order.pay()
        self.assertEqual(order.state_name, "Paid")
        with self.assertRaises(InvalidTransition):
            Order(OnHold()).ship()


if __name__ == "__main__":
    unittest.main()
