"""Задача 6.8: параметричний поліморфізм."""


def largest(items, key=None):
    """Найбільший елемент (працює з будь-якими порівнянними типами)."""
    items = list(items)
    if not items:
        raise ValueError("Послідовність порожня")
    return max(items, key=key)


class TypedList:
    """Список, що приймає лише елементи заданого типу."""

    def __init__(self, item_type):
        """Створює порожній список для типу item_type."""
        self._type = item_type
        self._items = []

    def append(self, item):
        """Додає елемент; інший тип — TypeError."""
        if not isinstance(item, self._type):
            raise TypeError(
                f"Очікувався {self._type.__name__}, "
                f"отримано {type(item).__name__}")
        self._items.append(item)

    def __len__(self):
        """Кількість елементів."""
        return len(self._items)

    def __getitem__(self, index):
        """Елемент за індексом."""
        return self._items[index]

    def __iter__(self):
        """Обхід елементів."""
        return iter(self._items)


class Version:
    """Приклад власного класу з __lt__."""

    def __init__(self, number):
        """Створює версію."""
        self.number = number

    def __lt__(self, other):
        """Порівняння за номером."""
        return self.number < other.number


def demo():
    """Показує largest() для різних типів і TypedList."""
    print(largest([3, 9, 4]), largest(["a", "zz", "b"]),
          largest(["a", "zz", "b"], key=len), largest([Version(2),
                                                        Version(5)]).number)
    ints = TypedList(int)
    ints.append(1)
    try:
        ints.append("2")
    except TypeError as error:
        print(error)


if __name__ == "__main__":
    demo()
