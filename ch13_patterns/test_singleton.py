"""Тести до задачі 13.1 (Singleton)."""
import unittest

from ch13_patterns.singleton import AppConfig


class TestSingleton(unittest.TestCase):
    """Тести AppConfig."""

    def setUp(self):
        """Скидає синглтон перед кожним тестом."""
        AppConfig.reset()

    def test_same_object(self):
        """Два виклики дають один і той самий об'єкт."""
        self.assertIs(AppConfig(), AppConfig())

    def test_shared_settings_and_default(self):
        """Налаштування спільні; відсутній ключ дає default."""
        AppConfig().set("a", 1)
        self.assertEqual(AppConfig().get("a"), 1)
        self.assertEqual(AppConfig().get("zzz", "x"), "x")
        self.assertIsNone(AppConfig().get("zzz"))

    def test_reset(self):
        """reset() дає новий порожній екземпляр."""
        first = AppConfig()
        first.set("a", 1)
        AppConfig.reset()
        second = AppConfig()
        self.assertIsNot(first, second)
        self.assertIsNone(second.get("a"))


if __name__ == "__main__":
    unittest.main()
