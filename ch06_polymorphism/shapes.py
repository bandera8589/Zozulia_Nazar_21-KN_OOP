"""Задача 6.1: фігури та функції над ними."""
import math


class Shape:
    """Базова фігура."""

    def area(self):
        """Площа (реалізують нащадки)."""
        raise NotImplementedError

    def perimeter(self):
        """Периметр (реалізують нащадки)."""
        raise NotImplementedError


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        """Створює коло з додатним радіусом."""
        if radius <= 0:
            raise ValueError("Радіус має бути додатним")
        self.radius = radius

    def area(self):
        """Площа кола."""
        return math.pi * self.radius ** 2

    def perimeter(self):
        """Довжина кола."""
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник із додатними сторонами."""
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Площа прямокутника."""
        return self.width * self.height

    def perimeter(self):
        """Периметр прямокутника."""
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Трикутник за трьома сторонами."""

    def __init__(self, a, b, c):
        """Створює трикутник; перевіряє нерівність трикутника."""
        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Такого трикутника не існує")
        self.sides = (a, b, c)

    def area(self):
        """Площа за формулою Герона."""
        p = self.perimeter() / 2
        a, b, c = self.sides
        return math.sqrt(p * (p - a) * (p - b) * (p - c))

    def perimeter(self):
        """Периметр трикутника."""
        return sum(self.sides)


def total_area(shapes):
    """Сумарна площа фігур."""
    return sum(s.area() for s in shapes)


def largest(shapes):
    """Фігура з найбільшою площею (None для порожнього списку)."""
    return max(shapes, key=lambda s: s.area(), default=None)


def sorted_by_area(shapes):
    """Фігури, відсортовані за площею за зростанням."""
    return sorted(shapes, key=lambda s: s.area())


def demo():
    """Показує роботу зі списком різних фігур."""
    shapes = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    print(round(total_area(shapes), 2), type(largest(shapes)).__name__)
    print([type(s).__name__ for s in sorted_by_area(shapes)])


if __name__ == "__main__":
    demo()
