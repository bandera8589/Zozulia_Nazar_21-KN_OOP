"""Задача 3.7: склад із прихованим словником."""


class Inventory:
    """Склад: товар → кількість (словник недоступний напряму)."""

    def __init__(self):
        """Створює порожній склад."""
        self._stock = {}

    def add(self, name, qty):
        """Додає qty одиниць товару."""
        if qty <= 0:
            raise ValueError("Кількість має бути додатною")
        self._stock[name] = self._stock.get(name, 0) + qty

    def remove(self, name, qty):
        """Забирає qty одиниць (не більше, ніж є)."""
        if qty <= 0:
            raise ValueError("Кількість має бути додатною")
        if qty > self.quantity(name):
            raise ValueError("На складі недостатньо товару")
        self._stock[name] -= qty
        if self._stock[name] == 0:
            del self._stock[name]

    def quantity(self, name):
        """Повертає кількість товару (0, якщо немає)."""
        return self._stock.get(name, 0)

    def items(self):
        """Повертає копію словника «товар → кількість»."""
        return dict(self._stock)


def demo():
    """Показує, що items() — копія."""
    inv = Inventory()
    inv.add("яблука", 10)
    inv.remove("яблука", 4)
    inv.items()["яблука"] = 999
    print(inv.quantity("яблука"), inv.items())


if __name__ == "__main__":
    demo()
