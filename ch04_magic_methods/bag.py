"""Задача 4.10: мультимножина."""


class Bag:
    """Мультимножина: елемент → кількість входжень."""

    def __init__(self, items=None):
        """Створює мультимножину з ітерованого набору елементів."""
        self._counts = {}
        for item in items or []:
            self[item] += 1

    def __getitem__(self, key):
        """Кількість входжень (0, якщо елемента немає)."""
        return self._counts.get(key, 0)

    def __setitem__(self, key, count):
        """Встановлює кількість; 0 видаляє елемент."""
        if not isinstance(count, int) or count < 0:
            raise ValueError("Кількість — невід'ємне ціле число")
        if count == 0:
            self._counts.pop(key, None)
        else:
            self._counts[key] = count

    def __len__(self):
        """Сума кількостей усіх елементів."""
        return sum(self._counts.values())

    def __contains__(self, key):
        """Чи є хоча б одне входження."""
        return key in self._counts

    def __add__(self, other):
        """Злиття двох мультимножин у нову."""
        if not isinstance(other, Bag):
            return NotImplemented
        result = Bag()
        for bag in (self, other):
            for key, count in bag._counts.items():
                result[key] += count
        return result

    def __eq__(self, other):
        """Рівність за кількостями."""
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    def __iter__(self):
        """Обхід елементів із повторами."""
        for key, count in self._counts.items():
            for _ in range(count):
                yield key

    def __repr__(self):
        """Технічне подання."""
        return f"Bag({list(self)!r})"


def demo():
    """Показує операції."""
    a, b = Bag("aab"), Bag("bcc")
    print(a["a"], a["z"], len(a), "a" in a, list(a + b), a == Bag("baa"))
    a["a"] = 0
    print(a)


if __name__ == "__main__":
    demo()
