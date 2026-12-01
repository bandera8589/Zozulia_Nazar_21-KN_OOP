"""Задача 10.10: власне відображення на основі MutableMapping."""
from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Склад: sku → кількість (невід'ємне ціле)."""

    def __init__(self, initial=None):
        """Створює склад, за потреби — з початковими даними."""
        self._data = {}
        self.update(initial or {})

    def __getitem__(self, sku):
        """Кількість за sku (KeyError, якщо немає)."""
        return self._data[sku]

    def __setitem__(self, sku, qty):
        """Задає кількість; перевіряє, що вона невід'ємне ціле."""
        if not isinstance(qty, int) or isinstance(qty, bool) or qty < 0:
            raise ValueError("Кількість — невід'ємне ціле число")
        self._data[sku] = qty

    def __delitem__(self, sku):
        """Видаляє позицію."""
        del self._data[sku]

    def __iter__(self):
        """Обхід sku."""
        return iter(self._data)

    def __len__(self):
        """Кількість позицій."""
        return len(self._data)

    def total(self):
        """Загальна кількість одиниць."""
        return sum(self._data.values())


def demo():
    """Показує методи, отримані «безкоштовно»."""
    inv = Inventory({"A1": 5})
    inv.update({"B2": 3})
    print(inv.get("A1"), inv.get("zzz", 0), inv.pop("B2"), list(inv.items()),
          inv == {"A1": 5}, inv.total())


if __name__ == "__main__":
    demo()
