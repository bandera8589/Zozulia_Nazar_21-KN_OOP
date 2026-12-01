"""Тести до задачі 13.4 (Adapter)."""
import unittest

from ch13_patterns.adapters import (
    LegacySensor, LegacySensorAdapter, Logger, OldLogger, OldLoggerAdapter,
    TemperatureSensor, report)


class FixedSensor(TemperatureSensor):
    """Датчик зі сталою температурою."""

    def celsius(self):
        """Повертає 21.5."""
        return 21.5


class MemoryLogger(Logger):
    """Логер у пам'яті."""

    def __init__(self):
        """Створює порожній список."""
        self.messages = []

    def log(self, msg):
        """Запам'ятовує повідомлення."""
        self.messages.append(msg)


class TestAdapters(unittest.TestCase):
    """Тести адаптерів."""

    def test_sensor_conversion(self):
        """Перетворення °F у °C: 32 → 0, 212 → 100."""
        zero = LegacySensorAdapter(LegacySensor(32))
        boiling = LegacySensorAdapter(LegacySensor(212))
        self.assertAlmostEqual(zero.celsius(), 0)
        self.assertAlmostEqual(boiling.celsius(), 100)

    def test_logger_adapter(self):
        """Адаптований логер пише через write_line()."""
        old = OldLogger()
        OldLoggerAdapter(old).log("привіт")
        self.assertEqual(old.lines, ["INFO: привіт"])

    def test_client_with_adapters(self):
        """report() працює з адаптерами сторонніх класів."""
        old = OldLogger()
        report(LegacySensorAdapter(LegacySensor(212)), OldLoggerAdapter(old))
        self.assertEqual(old.lines, ["INFO: Температура: 100.0 °C"])

    def test_client_with_own_implementations(self):
        """Той самий report() працює з власними реалізаціями абстракцій."""
        memory = MemoryLogger()
        report(FixedSensor(), memory)
        self.assertEqual(memory.messages, ["Температура: 21.5 °C"])


if __name__ == "__main__":
    unittest.main()
