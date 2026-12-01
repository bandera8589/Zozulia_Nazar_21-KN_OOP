"""Тести до задачі 6.6."""
import unittest

from ch06_polymorphism.dispatch import Calculator, describe


class TestDescribe(unittest.TestCase):
    """Тести describe()."""

    def test_each_type(self):
        """Окрема реалізація для кожного типу."""
        self.assertEqual(describe(5), "Ціле число 5")
        self.assertEqual(describe(2.5), "Дробове число 2.5")
        self.assertEqual(describe("abc"), "Рядок довжини 3")
        self.assertEqual(describe([1, 2]), "Список із 2 елементів")
        self.assertEqual(describe({"a": 1}), "Словник із 1 ключів")

    def test_default(self):
        """Тип без реєстрації обробляється за замовчуванням."""
        self.assertEqual(describe((1, 2)), "Об'єкт типу tuple")

    def test_empty_containers(self):
        """Порожні контейнери."""
        self.assertEqual(describe([]), "Список із 0 елементів")
        self.assertEqual(describe(""), "Рядок довжини 0")


class TestCalculator(unittest.TestCase):
    """Тести Calculator.add()."""

    def test_numbers_and_strings(self):
        """Числа додаються, рядки склеюються."""
        calc = Calculator()
        self.assertEqual(calc.add(1, 2, 3.5), 6.5)
        self.assertEqual(calc.add("a", "b"), "ab")

    def test_no_args_and_mixed(self):
        """Без аргументів — 0; суміш типів — TypeError."""
        calc = Calculator()
        self.assertEqual(calc.add(), 0)
        with self.assertRaises(TypeError):
            calc.add(1, "a")


if __name__ == "__main__":
    unittest.main()
