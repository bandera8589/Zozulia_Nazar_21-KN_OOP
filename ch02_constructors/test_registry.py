"""Тести до задачі 2.10."""
import unittest

from ch02_constructors.registry import Registry


class TestRegistry(unittest.TestCase):
    """Тести класу Registry."""

    def setUp(self):
        """Очищає реєстр перед кожним тестом."""
        Registry.clear()

    def test_all(self):
        """Усі створені об'єкти потрапляють у реєстр."""
        a, b = Registry("a"), Registry("b")
        self.assertEqual(Registry.all(), [a, b])

    def test_find(self):
        """Пошук існуючого й неіснуючого імені."""
        a = Registry("a")
        self.assertIs(Registry.find("a"), a)
        self.assertIsNone(Registry.find("zzz"))

    def test_clear(self):
        """Після clear реєстр порожній."""
        Registry("a")
        Registry.clear()
        self.assertEqual(Registry.all(), [])

    def test_all_returns_copy(self):
        """Зміна результату all() не змінює реєстр."""
        Registry("a")
        Registry.all().clear()
        self.assertEqual(len(Registry.all()), 1)


if __name__ == "__main__":
    unittest.main()
