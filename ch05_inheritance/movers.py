"""Задача 5.7: множинне успадкування та MRO."""


class Mover:
    """Кінець ланцюжка: нічого не додає."""

    def move(self):
        """Повертає порожній список способів пересування."""
        return []


class Flyer(Mover):
    """Вміє літати."""

    def move(self):
        """Додає «летить» до способів предків."""
        return ["летить"] + super().move()


class Swimmer(Mover):
    """Вміє плавати."""

    def move(self):
        """Додає «пливе» до способів предків."""
        return ["пливе"] + super().move()


class Walker(Mover):
    """Вміє ходити."""

    def move(self):
        """Додає «ходить» до способів предків."""
        return ["ходить"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: літає, плаває й ходить."""


def mro_names(cls):
    """Імена класів у порядку MRO."""
    return [c.__name__ for c in cls.__mro__]


def demo():
    """Показує MRO і способи пересування."""
    print(mro_names(Duck))
    print(Duck().move(), Walker().move())


if __name__ == "__main__":
    demo()
