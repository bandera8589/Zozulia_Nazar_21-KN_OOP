"""Задача 11.6 (L): незмінні фігури, підстановка коректна."""
from abc import ABC, abstractmethod


class Shape(ABC):
    """Незмінна фігура."""

    @abstractmethod
    def area(self):
        """Площа."""


class Rectangle(Shape):
    """Незмінний прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник із додатними сторонами."""
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Площа."""
        return self.width * self.height

    def resized(self, width, height):
        """Новий прямокутник з іншими сторонами."""
        return Rectangle(width, height)


class Square(Shape):
    """Незмінний квадрат (не нащадок Rectangle)."""

    def __init__(self, side):
        """Створює квадрат із додатною стороною."""
        if side <= 0:
            raise ValueError("Сторона має бути додатною")
        self.side = side

    def area(self):
        """Площа."""
        return self.side ** 2

    def scaled(self, factor):
        """Новий квадрат зі стороною, збільшеною в factor разів."""
        return Square(self.side * factor)


def stretch(rect):
    """Робить 5×4 і повертає площу — тепер завжди 20 для Rectangle."""
    return rect.resized(5, 4).area()


def total_area(shapes):
    """Сумарна площа будь-яких фігур (підстановка Shape коректна)."""
    return sum(s.area() for s in shapes)


def demo():
    """Показує коректну підстановку."""
    print(stretch(Rectangle(1, 1)), total_area([Rectangle(2, 3), Square(2)]))


if __name__ == "__main__":
    demo()
