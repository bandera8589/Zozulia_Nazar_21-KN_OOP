"""Задача 13.2: патерн Factory (з реєстром)."""
import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Абстракція фігури."""

    @abstractmethod
    def area(self):
        """Площа."""


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        """Створює коло."""
        self.radius = radius

    def area(self):
        """Площа кола."""
        return math.pi * self.radius ** 2


class Rect(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self.width = width
        self.height = height

    def area(self):
        """Площа прямокутника."""
        return self.width * self.height


class Square(Rect):
    """Квадрат."""

    def __init__(self, side):
        """Створює квадрат."""
        super().__init__(side, side)


class ShapeFactory:
    """Factory: створює фігури за назвою виду; нові види
    реєструються без зміни коду фабрики."""

    def __init__(self):
        """Створює фабрику з вбудованими видами."""
        self._creators = {}
        for kind, creator in (("circle", Circle), ("rect", Rect),
                              ("square", Square)):
            self.register(kind, creator)

    def register(self, kind, creator):
        """Реєструє вид і функцію/клас, що його створює."""
        self._creators[kind] = creator

    def create(self, kind, *args):
        """Створює фігуру; невідомий вид — ValueError."""
        if kind not in self._creators:
            raise ValueError(f"Невідомий вид фігури: {kind}")
        return self._creators[kind](*args)


def demo():
    """Показує фабрику."""
    factory = ShapeFactory()
    for args in (("rect", 2, 3), ("square", 2)):
        print(factory.create(*args).area())


if __name__ == "__main__":
    demo()
