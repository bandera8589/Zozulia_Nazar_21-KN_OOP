"""«Магазин» — кошик (Observer)."""
from ch13_patterns.shop_discounts import NoDiscount


class Cart:
    """Subject: сповіщує слухачів про події «added» і «removed»."""

    def __init__(self):
        """Створює порожній кошик."""
        self._items = []
        self._listeners = []

    def subscribe(self, listener):
        """Підписує слухача: функція listener(event, product)."""
        self._listeners.append(listener)

    def _notify(self, event, product):
        """Розсилає подію всім слухачам."""
        for listener in list(self._listeners):
            listener(event, product)

    def add(self, product):
        """Додає товар."""
        self._items.append(product)
        self._notify("added", product)

    def remove(self, product):
        """Видаляє товар (ValueError, якщо його немає)."""
        self._items.remove(product)
        self._notify("removed", product)

    def items(self):
        """Товари в кошику (кортеж)."""
        return tuple(self._items)

    def total(self, discount=None):
        """Сума з ПДВ після застосування знижки (за замовчуванням — без)."""
        amount = sum(p.price_with_vat() for p in self._items)
        return (discount or NoDiscount()).apply(amount)
