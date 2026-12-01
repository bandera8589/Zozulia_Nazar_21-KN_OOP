"""Задача 7.5: протокол Drawable (структурна типізація)."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Протокол: усе, що має метод draw()."""

    def draw(self):
        """Повертає рядок-зображення."""


class Circle:
    """Коло (не наслідує Drawable)."""

    def draw(self):
        """Малює коло."""
        return "○"


class Label:
    """Підпис (не наслідує Drawable)."""

    def __init__(self, text):
        """Створює підпис."""
        self.text = text

    def draw(self):
        """Малює текст підпису."""
        return f"[{self.text}]"


class Invisible:
    """Об'єкт без draw()."""


def render_all(items):
    """Малює лише те, що відповідає протоколу Drawable."""
    return [item.draw() for item in items if isinstance(item, Drawable)]


def demo():
    """Показує малювання сумішшю об'єктів."""
    print(render_all([Circle(), Label("Привіт"), Invisible(), 42]))


if __name__ == "__main__":
    demo()
