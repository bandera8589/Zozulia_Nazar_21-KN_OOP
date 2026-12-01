"""Задача 2.9: піца з ланцюжком викликів."""

BASE_PRICES = {25: 100, 30: 130, 35: 160}
TOPPING_PRICE = 10


class Pizza:
    """Піца: розмір і список добавок."""

    def __init__(self, size=30, toppings=None):
        """Створює піцу; кожен об'єкт має власний список добавок."""
        if size not in BASE_PRICES:
            raise ValueError(f"Розмір має бути одним з {list(BASE_PRICES)}")
        self.size = size
        self.toppings = list(toppings) if toppings else []

    def add(self, topping):
        """Додає добавку й повертає self для ланцюжка викликів."""
        self.toppings.append(topping)
        return self

    def price(self):
        """Базова ціна за розмір + 10 за кожну добавку."""
        return BASE_PRICES[self.size] + TOPPING_PRICE * len(self.toppings)


def demo():
    """Показує ланцюжок і незалежність списків."""
    a = Pizza().add("сир").add("гриби")
    b, c = Pizza(35), Pizza(25, ["ковбаса"])
    print(a.price(), b.price(), c.price(), b.toppings)


if __name__ == "__main__":
    demo()
