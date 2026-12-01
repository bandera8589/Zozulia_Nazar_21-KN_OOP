"""Задача 3.9: коло з кешованою площею."""
import math


class Circle:
    """Коло; площа перераховується лише після зміни радіуса."""

    def __init__(self, radius):
        """Створює коло."""
        self.compute_count = 0
        self._area = None
        self.radius = radius

    @property
    def radius(self):
        """Радіус (> 0)."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Встановлює радіус і скидає кеш площі."""
        if value <= 0:
            raise ValueError("Радіус має бути додатним")
        self._radius = value
        self._area = None

    @property
    def area(self):
        """Площа (кешується)."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self.compute_count += 1
        return self._area


def demo():
    """Показує роботу кешу."""
    c = Circle(2)
    c.area, c.area, c.area
    print("Обчислень після 3 читань:", c.compute_count)
    c.radius = 3
    c.area
    print("Після зміни радіуса:", c.compute_count)


if __name__ == "__main__":
    demo()
