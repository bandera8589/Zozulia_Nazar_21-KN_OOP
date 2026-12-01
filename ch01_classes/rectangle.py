"""Задача 1.2: прямокутник."""


class Rectangle:
    """Прямокутник із додатними шириною та висотою."""

    def __init__(self, width, height):
        """Створює прямокутник; сторони мають бути додатними."""
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Повертає площу."""
        return self.width * self.height

    def perimeter(self):
        """Повертає периметр."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Повертає True, якщо сторони рівні."""
        return self.width == self.height


def demo():
    """Показує роботу двох прямокутників."""
    a, b = Rectangle(2, 3), Rectangle(4, 4)
    print(a.area(), a.perimeter(), a.is_square())
    print(b.area(), b.perimeter(), b.is_square())


if __name__ == "__main__":
    demo()
