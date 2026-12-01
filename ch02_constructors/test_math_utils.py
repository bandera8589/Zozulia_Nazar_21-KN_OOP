"""Тести до задачі 2.4."""
import unittest

from ch02_constructors.math_utils import MathUtils


class TestMathUtils(unittest.TestCase):
    """Тести класу MathUtils."""

    def test_gcd(self):
        """НСД, зокрема з нулем."""
        self.assertEqual(MathUtils.gcd(12, 18), 6)
        self.assertEqual(MathUtils.gcd(0, 5), 5)

    def test_is_prime(self):
        """Прості, складені та граничні числа."""
        self.assertTrue(MathUtils.is_prime(2))
        self.assertTrue(MathUtils.is_prime(97))
        self.assertFalse(MathUtils.is_prime(1))
        self.assertFalse(MathUtils.is_prime(91))

    def test_factorial(self):
        """Факторіал і його межі."""
        self.assertEqual(MathUtils.factorial(0), 1)
        self.assertEqual(MathUtils.factorial(5), 120)

    def test_fibonacci(self):
        """Числа Фібоначчі."""
        values = [MathUtils.fibonacci(n) for n in range(8)]
        self.assertEqual(values, [0, 1, 1, 2, 3, 5, 8, 13])

    def test_negative(self):
        """Від'ємні аргументи відхиляються."""
        with self.assertRaises(ValueError):
            MathUtils.factorial(-1)
        with self.assertRaises(ValueError):
            MathUtils.fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
