"""Задача 5.4: Shape → Rectangle → Square."""


class Shape:
    """Базова фігура з іменем."""

    def __init__(self, name):
        """Створює фігуру."""
        self.name = name

    def area(self):
        """Площа (у базовій фігурі — 0)."""
        return 0


class Rectangle(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник із додатними сторонами."""
        super().__init__("Прямокутник")
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Площа прямокутника."""
        return self.width * self.height


class Square(Rectangle):
    """Квадрат: прямокутник з однаковими сторонами."""

    def __init__(self, side):
        """Викликає конструктор Rectangle з однаковими сторонами."""
        super().__init__(side, side)
        self.name = "Квадрат"


def demo():
    """Показує ланцюжок успадкування."""
    for s in (Shape("Фігура"), Rectangle(2, 3), Square(4)):
        print(s.name, s.area(), type(s).__mro__[1].__name__)


if __name__ == "__main__":
    demo()
