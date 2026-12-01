"""Задача 3.2: температура з валідацією."""

ABSOLUTE_ZERO = -273.15


class Temperature:
    """Температура з властивостями celsius і fahrenheit."""

    def __init__(self, celsius=0.0):
        """Створює температуру в градусах Цельсія."""
        self.celsius = celsius

    @property
    def celsius(self):
        """Температура в °C."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Встановлює °C; нижче −273.15 заборонено."""
        if value < ABSOLUTE_ZERO:
            raise ValueError("Нижче абсолютного нуля")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Температура в °F (обчислюється)."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Встановлює температуру в °F."""
        self.celsius = (value - 32) * 5 / 9


def demo():
    """Показує синхронність двох властивостей."""
    t = Temperature(100)
    print(t.fahrenheit)
    t.fahrenheit = 32
    print(t.celsius)


if __name__ == "__main__":
    demo()
