"""Задача 7.1: абстрактна фігура."""
import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Абстрактна фігура: створити її напряму не можна."""

    @abstractmethod
    def area(self):
        """Площа."""

    @abstractmethod
    def perimeter(self):
        """Периметр."""

    def describe(self):
        """Опис фігури (звичайний метод, що використовує абстрактні)."""
        return (f"{type(self).__name__}: площа {self.area():.2f}, "
                f"периметр {self.perimeter():.2f}")


class Rect(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник із додатними сторонами."""
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Площа."""
        return self.width * self.height

    def perimeter(self):
        """Периметр."""
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        """Створює коло з додатним радіусом."""
        if radius <= 0:
            raise ValueError("Радіус має бути додатним")
        self.radius = radius

    def area(self):
        """Площа."""
        return math.pi * self.radius ** 2

    def perimeter(self):
        """Довжина кола."""
        return 2 * math.pi * self.radius


def demo():
    """Показує реалізації та заборону створення Shape."""
    for shape in (Rect(2, 3), Circle(1)):
        print(shape.describe())
    try:
        Shape()
    except TypeError as error:
        print("TypeError:", error)


if __name__ == "__main__":
    demo()
