"""Задача 1.1: точка на площині."""
import math


class Point:
    """Точка на площині з координатами (x, y)."""

    def __init__(self, x=0.0, y=0.0):
        """Створює точку; без аргументів — початок координат."""
        self.x = x
        self.y = y

    def distance_to(self, other):
        """Повертає відстань до іншої точки."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx, dy):
        """Зсуває точку на (dx, dy)."""
        self.x += dx
        self.y += dy

    def is_origin(self):
        """Повертає True, якщо це початок координат."""
        return self.x == 0 and self.y == 0


def demo():
    """Показує, що дані об'єктів незалежні."""
    a, b = Point(), Point(3, 4)
    a.move(1, 1)
    print(f"a=({a.x}, {a.y}), b=({b.x}, {b.y})")
    print("Відстань:", a.distance_to(b))


if __name__ == "__main__":
    demo()
