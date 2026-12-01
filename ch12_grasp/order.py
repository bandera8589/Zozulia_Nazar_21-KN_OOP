"""Задача 12.1: Information Expert."""


class Product:
    """Товар: назва та ціна."""

    def __init__(self, name, price):
        """Створює товар із невід'ємною ціною."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.name = name
        self.price = price


class OrderLine:
    """Рядок замовлення.

    GRASP — Information Expert: рядок знає і товар, і кількість,
    тому саме він рахує свою вартість subtotal().
    """

    def __init__(self, product, qty):
        """Створює рядок із додатною кількістю."""
        if qty <= 0:
            raise ValueError("Кількість має бути додатною")
        self.product = product
        self.qty = qty

    def subtotal(self):
        """Вартість рядка."""
        return self.product.price * self.qty


class Order:
    """Замовлення.

    GRASP — Information Expert: замовлення володіє рядками й знижкою,
    тому саме воно рахує total(); окремого «калькулятора» немає.
    """

    def __init__(self, discount_pct=0):
        """Створює замовлення зі знижкою 0..100 %."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Знижка має бути від 0 до 100")
        self._discount = discount_pct
        self._lines = []

    def add(self, product, qty):
        """Додає рядок."""
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Сума рядків мінус знижка."""
        subtotal = sum(line.subtotal() for line in self._lines)
        return subtotal * (100 - self._discount) / 100


def demo():
    """Показує розрахунок."""
    order = Order(10)
    order.add(Product("Хліб", 30), 2)
    order.add(Product("Молоко", 40), 1)
    print(order.total())


if __name__ == "__main__":
    demo()
