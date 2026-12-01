"""Задача 1.6: вимикач."""


class LightSwitch:
    """Вимикач зі станом і лічильником перемикань."""

    def __init__(self):
        """Створює вимкнений вимикач."""
        self._on = False
        self._switches = 0

    def toggle(self):
        """Перемикає стан."""
        self._on = not self._on
        self._switches += 1

    def is_on(self):
        """Повертає True, якщо увімкнено."""
        return self._on

    def switches(self):
        """Повертає кількість перемикань."""
        return self._switches


def demo():
    """Показує незалежність двох вимикачів."""
    a, b = LightSwitch(), LightSwitch()
    a.toggle()
    a.toggle()
    a.toggle()
    print("a:", a.is_on(), a.switches(), "| b:", b.is_on(), b.switches())


if __name__ == "__main__":
    demo()
