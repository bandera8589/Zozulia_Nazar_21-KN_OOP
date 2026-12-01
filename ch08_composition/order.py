"""Задача 8.5: замовлення містить рядки (композиція)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Товар."""

    name: str
    price: float


@dataclass(frozen=True)
class OrderLine:
    """Незмінний рядок замовлення."""

    product: Product
    qty: int

    def cost(self):
        """Вартість рядка."""
        return self.product.price * self.qty


class Order:
    """Замовлення. Зв'язок із OrderLine — композиція: рядки створює
    саме замовлення, назовні вони віддаються лише для читання."""

    def __init__(self):
        """Створює порожнє замовлення."""
        self._lines = []

    def add(self, product, qty):
        """Додає товар; однакові товари об'єднуються."""
        if qty <= 0:
            raise ValueError("Кількість має бути додатною")
        for i, line in enumerate(self._lines):
            if line.product == product:
                self._lines[i] = OrderLine(product, line.qty + qty)
                return
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Загальна вартість."""
        return sum(line.cost() for line in self._lines)

    def lines(self):
        """Рядки замовлення у вигляді кортежу (лише читання)."""
        return tuple(self._lines)


def demo():
    """Показує об'єднання однакових товарів."""
    order, milk = Order(), Product("Молоко", 40)
    order.add(milk, 2)
    order.add(milk, 3)
    order.add(Product("Хліб", 30), 1)
    print(order.lines(), order.total())


if __name__ == "__main__":
    demo()
