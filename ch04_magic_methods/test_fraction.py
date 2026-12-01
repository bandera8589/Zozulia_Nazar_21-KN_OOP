"""Тести до задачі 4.2."""
import unittest

from ch04_magic_methods.fraction import Fraction


class TestFraction(unittest.TestCase):
    """Тести класу Fraction."""

    def test_reduction_and_sign(self):
        """Скорочення та перенесення знака в чисельник."""
        f = Fraction(2, -4)
        self.assertEqual((f.numerator, f.denominator), (-1, 2))
        self.assertEqual(Fraction(0, 5), Fraction(0, 1))

    def test_arithmetic(self):
        """Чотири арифметичні операції."""
        a, b = Fraction(1, 2), Fraction(1, 3)
        self.assertEqual(a + b, Fraction(5, 6))
        self.assertEqual(a - b, Fraction(1, 6))
        self.assertEqual(a * b, Fraction(1, 6))
        self.assertEqual(a / b, Fraction(3, 2))

    def test_with_int_both_sides(self):
        """Операції з цілим справа й зліва."""
        self.assertEqual(Fraction(1, 2) + 1, Fraction(3, 2))
        self.assertEqual(2 * Fraction(1, 2), Fraction(1))

    def test_comparisons_and_hash(self):
        """Порівняння та хеш однакових дробів."""
        a, b = Fraction(1, 2), Fraction(2, 3)
        self.assertTrue(a < b and a <= b and b > a and b >= a)
        self.assertEqual(hash(Fraction(1, 2)), hash(Fraction(2, 4)))

    def test_float_and_str(self):
        """float() і рядкові подання."""
        self.assertEqual(float(Fraction(1, 4)), 0.25)
        self.assertEqual((str(Fraction(3, 1)), str(Fraction(1, 2))),
                         ("3", "1/2"))

    def test_invalid(self):
        """Нульовий знаменник, ділення на нуль, несумісний тип."""
        with self.assertRaises(ValueError):
            Fraction(1, 0)
        with self.assertRaises(ValueError):
            Fraction(1, 2) / Fraction(0, 1)
        with self.assertRaises(TypeError):
            Fraction(1, 2) + "a"


if __name__ == "__main__":
    unittest.main()
