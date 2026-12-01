"""Задача 13.9: патерн State."""


class InvalidTransition(Exception):
    """Недопустимий перехід між станами замовлення."""


class State:
    """Базовий стан: усі переходи за замовчуванням заборонені."""

    name = "?"

    def pay(self):
        """Оплата."""
        raise InvalidTransition(f"{self.name}: оплата неможлива")

    def ship(self):
        """Відправлення."""
        raise InvalidTransition(f"{self.name}: відправлення неможливе")

    def deliver(self):
        """Доставка."""
        raise InvalidTransition(f"{self.name}: доставка неможлива")

    def cancel(self):
        """Скасування."""
        raise InvalidTransition(f"{self.name}: скасування неможливе")


class New(State):
    """Нове замовлення."""

    name = "New"

    def pay(self):
        """Переходить у Paid."""
        return Paid()

    def cancel(self):
        """Переходить у Cancelled."""
        return Cancelled()


class Paid(State):
    """Оплачене замовлення."""

    name = "Paid"

    def ship(self):
        """Переходить у Shipped."""
        return Shipped()

    def cancel(self):
        """Переходить у Cancelled."""
        return Cancelled()


class Shipped(State):
    """Відправлене замовлення."""

    name = "Shipped"

    def deliver(self):
        """Переходить у Delivered."""
        return Delivered()


class Delivered(State):
    """Доставлене замовлення (кінцевий стан)."""

    name = "Delivered"


class Cancelled(State):
    """Скасоване замовлення (кінцевий стан)."""

    name = "Cancelled"
