"""Задача 6.3: качина типізація (без спільного предка)."""


class Duck:
    """Качка."""

    def quote(self):
        """Цитата качки."""
        return "Кря!"


class Robot:
    """Робот."""

    def quote(self):
        """Цитата робота."""
        return "Біп-буп."


class Person:
    """Людина."""

    def quote(self):
        """Цитата людини."""
        return "Привіт!"


class Rock:
    """Камінь: цитувати не вміє."""


def chorus(objs):
    """Збирає цитати; об'єкти без quote() пропускаються."""
    result = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if callable(quote):
            result.append(quote())
    return result


def demo():
    """Показує хор із різнорідних об'єктів."""
    print(chorus([Duck(), Robot(), Rock(), Person()]))


if __name__ == "__main__":
    demo()
