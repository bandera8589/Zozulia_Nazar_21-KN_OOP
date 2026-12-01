"""Задача 2.2: температура та альтернативні конструктори."""

ABSOLUTE_ZERO = -273.15


class Temperature:
    """Температура в градусах Цельсія."""

    def __init__(self, celsius):
        """Створює температуру; нижче абсолютного нуля — помилка."""
        if not Temperature.is_valid(celsius):
            raise ValueError("Нижче абсолютного нуля")
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створює температуру з градусів Фаренгейта."""
        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k):
        """Створює температуру з кельвінів."""
        return cls(k + ABSOLUTE_ZERO)

    @staticmethod
    def is_valid(c):
        """Перевіряє, що значення не нижче абсолютного нуля."""
        return c >= ABSOLUTE_ZERO

    def to_fahrenheit(self):
        """Повертає значення у градусах Фаренгейта."""
        return self.celsius * 9 / 5 + 32


def demo():
    """Показує три способи створення."""
    a = Temperature(100)
    b = Temperature.from_fahrenheit(32)
    c = Temperature.from_kelvin(0)
    print(a.to_fahrenheit(), b.celsius, c.celsius)


if __name__ == "__main__":
    demo()
