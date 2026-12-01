"""Задача 13.4: патерн Adapter."""
from abc import ABC, abstractmethod


class LegacySensor:
    """Стороння клас: віддає температуру у °F."""

    def __init__(self, fahrenheit):
        """Створює датчик із фіксованим показом."""
        self._value = fahrenheit

    def read_fahrenheit(self):
        """Повертає показ у °F."""
        return self._value


class OldLogger:
    """Стороння клас: пише рядки з рівнем."""

    def __init__(self):
        """Створює порожній журнал."""
        self.lines = []

    def write_line(self, level, text):
        """Записує рядок."""
        self.lines.append(f"{level}: {text}")


class TemperatureSensor(ABC):
    """Цільовий інтерфейс датчика."""

    @abstractmethod
    def celsius(self):
        """Температура в °C."""


class Logger(ABC):
    """Цільовий інтерфейс логера."""

    @abstractmethod
    def log(self, msg):
        """Записує повідомлення."""


class LegacySensorAdapter(TemperatureSensor):
    """Adapter: LegacySensor → TemperatureSensor."""

    def __init__(self, legacy):
        """Обгортає стороній датчик."""
        self._legacy = legacy

    def celsius(self):
        """Переводить °F у °C."""
        return (self._legacy.read_fahrenheit() - 32) * 5 / 9


class OldLoggerAdapter(Logger):
    """Adapter: OldLogger → Logger."""

    def __init__(self, old):
        """Обгортає старий логер."""
        self._old = old

    def log(self, msg):
        """Пише з рівнем INFO."""
        self._old.write_line("INFO", msg)


def report(sensor, logger):
    """Клієнтський код: залежить лише від абстракцій."""
    logger.log(f"Температура: {sensor.celsius():.1f} °C")


def demo():
    """Показує адаптовані класи."""
    old = OldLogger()
    report(LegacySensorAdapter(LegacySensor(212)), OldLoggerAdapter(old))
    print(old.lines)


if __name__ == "__main__":
    demo()
