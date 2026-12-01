"""Тести до задачі 4.3."""
import unittest

from ch04_magic_methods.time_of_day import Time


class TestTime(unittest.TestCase):
    """Тести класу Time."""

    def test_normalization_and_str(self):
        """Нормалізація та формат ГГ:ХХ:СС."""
        self.assertEqual(str(Time(1, 70, 70)), "02:11:10")
        self.assertEqual(str(Time()), "00:00:00")

    def test_add_sub(self):
        """Додавання й віднімання."""
        self.assertEqual(Time(0, 59, 30) + Time(0, 0, 30), Time(1))
        self.assertEqual(Time(1) - Time(0, 30), Time(0, 30))

    def test_sub_not_below_zero(self):
        """Граничний випадок: результат 0 можна, менше — ні."""
        self.assertEqual(Time(1) - Time(1), Time())
        with self.assertRaises(ValueError):
            Time(0, 1) - Time(0, 2)

    def test_comparison_and_hash(self):
        """Порівняння та хеш."""
        self.assertTrue(Time(0, 1) == Time(0, 0, 60))
        self.assertTrue(Time(0, 1) < Time(0, 2))
        self.assertEqual(len({Time(0, 1), Time(0, 0, 60)}), 1)

    def test_invalid(self):
        """Некоректні вхідні дані та типи."""
        with self.assertRaises(ValueError):
            Time(-1)
        with self.assertRaises(ValueError):
            Time(1.5)
        with self.assertRaises(TypeError):
            Time(1) + 5


if __name__ == "__main__":
    unittest.main()
