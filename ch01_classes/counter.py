"""Задача 1.3: лічильник."""


class Counter:
    """Лічильник, що починається з нуля й не буває від'ємним."""

    def __init__(self):
        """Створює лічильник зі значенням 0."""
        self._value = 0

    def increment(self):
        """Збільшує значення на 1."""
        self._value += 1

    def decrement(self):
        """Зменшує значення на 1, але не нижче 0."""
        if self._value > 0:
            self._value -= 1

    def reset(self):
        """Скидає значення до 0."""
        self._value = 0

    def value(self):
        """Повертає поточне значення."""
        return self._value


def demo():
    """Показує незалежність двох лічильників."""
    a, b = Counter(), Counter()
    a.increment()
    a.increment()
    b.decrement()
    print("a =", a.value(), "b =", b.value())


if __name__ == "__main__":
    demo()
