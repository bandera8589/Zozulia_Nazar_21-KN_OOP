"""Тести до задачі 2.5."""
import unittest

from ch02_constructors.config import Config


class TestConfig(unittest.TestCase):
    """Тести класу Config."""

    def test_default_value(self):
        """Без власного значення повертається значення за замовчуванням."""
        self.assertEqual(Config().get("theme"), "light")

    def test_own_value_wins(self):
        """Власне значення перекриває значення за замовчуванням."""
        self.assertEqual(Config({"theme": "dark"}).get("theme"), "dark")

    def test_objects_independent(self):
        """Зміна одного об'єкта не торкається іншого й defaults."""
        a, b = Config(), Config()
        a.set("theme", "dark")
        self.assertEqual(b.get("theme"), "light")
        self.assertEqual(Config.defaults["theme"], "light")

    def test_unknown_key(self):
        """Невідомий ключ дає None."""
        self.assertIsNone(Config().get("x"))

    def test_input_dict_is_copied(self):
        """Зміна переданого словника не впливає на об'єкт."""
        source = {"theme": "dark"}
        c = Config(source)
        source["theme"] = "blue"
        self.assertEqual(c.get("theme"), "dark")


if __name__ == "__main__":
    unittest.main()
