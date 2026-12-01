"""Задача 1.8: товар зі знижкою."""


class Product:
    """Товар: назва, ціна, знижка у відсотках."""

    def __init__(self, name, price, discount=0):
        """Створює товар; ціна не від'ємна."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.name = name
        self.price = price
        self.discount = 0
        self.set_discount(discount)

    def set_discount(self, percent):
        """Встановлює знижку 0..100 %."""
        if not 0 <= percent <= 100:
            raise ValueError("Знижка має бути від 0 до 100")
        self.discount = percent

    def final_price(self):
        """Повертає ціну зі знижкою."""
        return self.price * (100 - self.discount) / 100

    def total(self, qty):
        """Повертає вартість qty одиниць."""
        if qty < 0:
            raise ValueError("Кількість не може бути від'ємною")
        return self.final_price() * qty


def demo():
    """Показує незалежність двох товарів."""
    a, b = Product("Хліб", 30), Product("Молоко", 50, 10)
    print(a.final_price(), b.final_price(), b.total(3))


if __name__ == "__main__":
    demo()
