"""Задача 5.8: міксини ReprMixin та EqMixin."""


class ReprMixin:
    """Автоматичний __repr__ за атрибутами об'єкта."""

    def __repr__(self):
        """Вигляд «Клас(a=1, b=2)»."""
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({fields})"


class EqMixin:
    """Автоматичний __eq__ за атрибутами об'єкта."""

    def __eq__(self, other):
        """Рівність однакових типів із рівними атрибутами."""
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)

    __hash__ = None


class Point(ReprMixin, EqMixin):
    """Точка (використовує обидва міксини)."""

    def __init__(self, x, y):
        """Створює точку."""
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Книга (використовує обидва міксини)."""

    def __init__(self, title, author, year):
        """Створює книгу."""
        self.title = title
        self.author = author
        self.year = year


def demo():
    """Показує repr і порівняння."""
    print(Point(1, 2), Point(1, 2) == Point(1, 2), Point(1, 2) == Point(2, 1))
    print(Book("Кобзар", "Шевченко", 1840))


if __name__ == "__main__":
    demo()
