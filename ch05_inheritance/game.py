"""Задача 5.10: предмети гри та інвентар."""


class Item:
    """Предмет: назва та вага."""

    def __init__(self, name, weight):
        """Створює предмет; вага невід'ємна."""
        if weight < 0:
            raise ValueError("Вага не може бути від'ємною")
        self.name = name
        self.weight = weight


class Weapon(Item):
    """Зброя зі шкодою."""

    def __init__(self, name, weight, damage):
        """Створює зброю."""
        super().__init__(name, weight)
        self.damage = damage


class Potion(Item):
    """Зілля з лікуванням."""

    def __init__(self, name, weight, healing):
        """Створює зілля."""
        super().__init__(name, weight)
        self.healing = healing


class Armor(Item):
    """Броня із захистом."""

    def __init__(self, name, weight, defense):
        """Створює броню."""
        super().__init__(name, weight)
        self.defense = defense


class Inventory:
    """Інвентар гравця."""

    def __init__(self):
        """Створює порожній інвентар."""
        self._items = []

    def add(self, item):
        """Додає предмет (лише Item)."""
        if not isinstance(item, Item):
            raise TypeError("Можна додавати лише предмети Item")
        self._items.append(item)

    def total_weight(self):
        """Загальна вага."""
        return sum(item.weight for item in self._items)

    def of_type(self, cls):
        """Усі предмети заданого типу (з нащадками)."""
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self):
        """Зброя з найбільшою шкодою або None."""
        return max(self.of_type(Weapon), key=lambda w: w.damage,
                   default=None)


def demo():
    """Показує інвентар."""
    inv = Inventory()
    for item in (Weapon("Меч", 5, 30), Weapon("Лук", 2, 20),
                 Potion("Зілля", 1, 50), Armor("Щит", 8, 15)):
        inv.add(item)
    print(inv.total_weight(), inv.strongest_weapon().name,
          [p.name for p in inv.of_type(Potion)])


if __name__ == "__main__":
    demo()
