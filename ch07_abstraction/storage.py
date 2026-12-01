"""Задача 7.3: інтерфейс сховища, обгортка та резервне копіювання."""
from abc import ABC, abstractmethod


class Storage(ABC):
    """Інтерфейс сховища «ключ → значення»."""

    @abstractmethod
    def save(self, key, value):
        """Зберігає значення."""

    @abstractmethod
    def load(self, key):
        """Повертає значення; KeyError, якщо ключа немає."""

    @abstractmethod
    def delete(self, key):
        """Видаляє ключ."""

    @abstractmethod
    def keys(self):
        """Повертає список ключів."""


class MemoryStorage(Storage):
    """Сховище в пам'яті."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._data = {}

    def save(self, key, value):
        """Зберігає значення."""
        self._data[key] = value

    def load(self, key):
        """Повертає значення або кидає KeyError."""
        return self._data[key]

    def delete(self, key):
        """Видаляє ключ (KeyError, якщо немає)."""
        del self._data[key]

    def keys(self):
        """Список ключів."""
        return list(self._data)


class CountingStorage(Storage):
    """Обгортка, що рахує операції над іншим сховищем."""

    def __init__(self, inner):
        """Обгортає сховище inner."""
        self._inner = inner
        self.operations = 0

    def save(self, key, value):
        """Рахує й делегує."""
        self.operations += 1
        self._inner.save(key, value)

    def load(self, key):
        """Рахує й делегує."""
        self.operations += 1
        return self._inner.load(key)

    def delete(self, key):
        """Рахує й делегує."""
        self.operations += 1
        self._inner.delete(key)

    def keys(self):
        """Рахує й делегує."""
        self.operations += 1
        return self._inner.keys()


def backup(src, dst):
    """Копіює всі пари зі сховища src у dst; повертає кількість."""
    keys = src.keys()
    for key in keys:
        dst.save(key, src.load(key))
    return len(keys)


def demo():
    """Показує резервне копіювання через обгортку."""
    src, dst = MemoryStorage(), CountingStorage(MemoryStorage())
    src.save("a", 1)
    src.save("b", 2)
    print(backup(src, dst), dst.keys(), dst.operations)


if __name__ == "__main__":
    demo()
