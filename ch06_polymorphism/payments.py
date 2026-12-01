"""Задача 6.4: платіжні методи."""


class PaymentMethod:
    """Базовий платіжний метод."""

    def fee(self, amount):
        """Комісія за платіж (реалізують нащадки)."""
        raise NotImplementedError

    def pay(self, amount):
        """Повертає (списано, комісія)."""
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        fee = round(self.fee(amount), 2)
        return round(amount + fee, 2), fee


class Card(PaymentMethod):
    """Банківська картка: 1.5 %."""

    def fee(self, amount):
        """Комісія 1.5 %."""
        return amount * 0.015


class PayPal(PaymentMethod):
    """PayPal: 3 % + 5 грн."""

    def fee(self, amount):
        """Комісія 3 % + 5 грн."""
        return amount * 0.03 + 5


class Crypto(PaymentMethod):
    """Криптовалюта: 0.5 %."""

    def fee(self, amount):
        """Комісія 0.5 %."""
        return amount * 0.005


def cheapest(methods, amount):
    """Метод із найменшою комісією для суми (None для порожнього списку)."""
    return min(methods, key=lambda m: m.pay(amount)[1], default=None)


def demo():
    """Показує платежі різними методами."""
    methods = [Card(), PayPal(), Crypto()]
    for m in methods:
        print(type(m).__name__, m.pay(1000))
    print(type(cheapest(methods, 1000)).__name__)


if __name__ == "__main__":
    demo()
