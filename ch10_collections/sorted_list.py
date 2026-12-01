"""Задача 10.6: завжди відсортований список."""
from bisect import bisect_left, insort


class SortedList:
    """Колекція, що зберігає елементи відсортованими."""

    def __init__(self, items=None):
        """Створює колекцію з ітерованого набору."""
        self._items = sorted(items or [])

    def add(self, item):
        """Додає елемент на правильне місце."""
        insort(self._items, item)

    def remove(self, item):
        """Видаляє елемент; ValueError, якщо його немає."""
        index = bisect_left(self._items, item)
        if index == len(self._items) or self._items[index] != item:
            raise ValueError(f"{item!r} немає в колекції")
        del self._items[index]

    def __contains__(self, item):
        """Перевірка наявності двійковим пошуком."""
        index = bisect_left(self._items, item)
        return index < len(self._items) and self._items[index] == item

    def __len__(self):
        """Кількість елементів."""
        return len(self._items)

    def __getitem__(self, index):
        """Елемент за індексом (зріз повертає список)."""
        return self._items[index]

    def __iter__(self):
        """Обхід у зростаючому порядку."""
        return iter(self._items)

    def __repr__(self):
        """Технічне подання."""
        return f"SortedList({self._items!r})"


def demo():
    """Показує відсортованість."""
    s = SortedList([5, 1, 3])
    s.add(4)
    s.remove(1)
    print(s, 3 in s, 2 in s, s[0], len(s))


if __name__ == "__main__":
    demo()
