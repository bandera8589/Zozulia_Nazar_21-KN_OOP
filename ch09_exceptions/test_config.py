"""Тести до задачі 9.3."""
import unittest

from ch09_exceptions.config import ConfigError, load_port


class TestConfig(unittest.TestCase):
    """Тести load_port()."""

    def test_valid_port(self):
        """Порт у вигляді числа й рядка."""
        self.assertEqual(load_port({"port": 8080}), 8080)
        self.assertEqual(load_port({"port": "80"}), 80)

    def test_missing_key_cause(self):
        """Відсутній ключ: ConfigError із причиною KeyError."""
        with self.assertRaises(ConfigError) as ctx:
            load_port({})
        self.assertIsInstance(ctx.exception.__cause__, KeyError)

    def test_not_a_number_cause(self):
        """Нечислове значення: причина — ValueError (або TypeError)."""
        with self.assertRaises(ConfigError) as ctx:
            load_port({"port": "abc"})
        self.assertIsInstance(ctx.exception.__cause__, ValueError)
        with self.assertRaises(ConfigError) as ctx:
            load_port({"port": None})
        self.assertIsInstance(ctx.exception.__cause__, TypeError)

    def test_range_boundaries(self):
        """Межі 1 і 65535 допустимі, 0 і 65536 — ні (без причини)."""
        self.assertEqual(load_port({"port": 1}), 1)
        self.assertEqual(load_port({"port": 65535}), 65535)
        for bad in (0, 65536):
            with self.assertRaises(ConfigError) as ctx:
                load_port({"port": bad})
            self.assertIsNone(ctx.exception.__cause__)


if __name__ == "__main__":
    unittest.main()
