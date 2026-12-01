"""Задача 7.6: інтерфейс репозиторію."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Сутність «студент»."""

    id: int
    name: str


class Repository(ABC):
    """Інтерфейс сховища сутностей."""

    @abstractmethod
    def add(self, entity):
        """Додає сутність; дублікат id — ValueError."""

    @abstractmethod
    def get(self, id):
        """Повертає сутність за id; KeyError, якщо немає."""

    @abstractmethod
    def all(self):
        """Повертає список усіх сутностей."""

    @abstractmethod
    def remove(self, id):
        """Видаляє сутність за id; KeyError, якщо немає."""


class InMemoryRepository(Repository):
    """Репозиторій у пам'яті."""

    def __init__(self):
        """Створює порожній репозиторій."""
        self._items = {}

    def add(self, entity):
        """Додає сутність."""
        if entity.id in self._items:
            raise ValueError(f"Дублікат id: {entity.id}")
        self._items[entity.id] = entity

    def get(self, id):
        """Повертає сутність за id."""
        return self._items[id]

    def all(self):
        """Усі сутності."""
        return list(self._items.values())

    def remove(self, id):
        """Видаляє сутність."""
        del self._items[id]


def demo():
    """Показує роботу репозиторію."""
    repo = InMemoryRepository()
    repo.add(Student(1, "Іван"))
    repo.add(Student(2, "Олена"))
    repo.remove(1)
    print(repo.all(), repo.get(2).name)


if __name__ == "__main__":
    demo()
