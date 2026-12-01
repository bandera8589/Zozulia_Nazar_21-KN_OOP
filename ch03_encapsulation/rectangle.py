"""Задача 3.5: прямокутник із властивостями."""


def _positive(value):
    """Повертає значення, якщо воно додатне, інакше ValueError."""
    if value <= 0:
        raise ValueError("Сторона має бути додатною")
    return value


class Rectangle:
    """Прямокутник; площа й периметр обчислюються."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self.width = width
        self.height = height

    @property
    def width(self):
        """Ширина (> 0)."""
        return self._width

    @width.setter
    def width(self, value):
        """Встановлює ширину."""
        self._width = _positive(value)

    @property
    def height(self):
        """Висота (> 0)."""
        return self._height

    @height.setter
    def height(self, value):
        """Встановлює висоту."""
        self._height = _positive(value)

    @property
    def area(self):
        """Площа (лише читання)."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Периметр (лише читання)."""
        return 2 * (self._width + self._height)


def demo():
    """Показує перерахунок після зміни сторони."""
    r = Rectangle(2, 3)
    print(r.area, r.perimeter)
    r.width = 10
    print(r.area, r.perimeter)


if __name__ == "__main__":
    demo()
