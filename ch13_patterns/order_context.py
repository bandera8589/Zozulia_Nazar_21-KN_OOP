"""Контекст «Замовлення» для патерна State (задача 13.9)."""
from ch13_patterns.order_state import InvalidTransition, New


class Order:
    """Контекст: делегує дії поточному стану."""

    def __init__(self, state=None):
        """Створює замовлення (за замовчуванням у стані New)."""
        self._state = state or New()

    @property
    def state_name(self):
        """Назва поточного стану."""
        return self._state.name

    def pay(self):
        """Оплатити."""
        self._state = self._state.pay()

    def ship(self):
        """Відправити."""
        self._state = self._state.ship()

    def deliver(self):
        """Доставити."""
        self._state = self._state.deliver()

    def cancel(self):
        """Скасувати."""
        self._state = self._state.cancel()


def demo():
    """Показує життєвий цикл."""
    order = Order()
    for action in (order.pay, order.ship, order.deliver):
        action()
        print(order.state_name)
    try:
        order.cancel()
    except InvalidTransition as error:
        print(error)


if __name__ == "__main__":
    demo()
