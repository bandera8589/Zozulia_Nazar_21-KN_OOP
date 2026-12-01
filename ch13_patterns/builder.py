"""Задача 13.3: патерн Builder (+ Director)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Pizza:
    """Незмінна піца."""

    size: int
    sauce: str
    toppings: tuple


class PizzaBuilder:
    """Builder: збирає піцу крок за кроком (методи повертають self)."""

    def __init__(self):
        """Створює порожній білдер."""
        self._size = None
        self._sauce = None
        self._toppings = []

    def size(self, value):
        """Задає розмір (см)."""
        if value <= 0:
            raise ValueError("Розмір має бути додатним")
        self._size = value
        return self

    def sauce(self, value):
        """Задає соус."""
        self._sauce = value
        return self

    def topping(self, value):
        """Додає начинку."""
        self._toppings.append(value)
        return self

    def build(self):
        """Перевіряє обов'язкові параметри й повертає Pizza."""
        if self._size is None or self._sauce is None:
            raise ValueError("Потрібні розмір і соус")
        return Pizza(self._size, self._sauce, tuple(self._toppings))


class PizzaDirector:
    """Director: готові рецепти поверх будь-якого білдера."""

    def __init__(self, builder):
        """Приймає білдер."""
        self._builder = builder

    def margherita(self):
        """Піца «Маргарита»."""
        return self._builder.size(30).sauce("томатний").topping("моцарела") \
            .build()

    def pepperoni(self):
        """Піца «Пепероні»."""
        return self._builder.size(35).sauce("томатний") \
            .topping("пепероні").topping("сир").build()


def demo():
    """Показує білдер і директора."""
    print(PizzaDirector(PizzaBuilder()).pepperoni())
    print(PizzaBuilder().size(25).sauce("білий").build())


if __name__ == "__main__":
    demo()
