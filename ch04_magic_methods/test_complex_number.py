"""Тести до задачі 4.5."""
import unittest

from ch04_magic_methods.complex_number import Complex


class TestComplex(unittest.TestCase):
    """Тести класу Complex."""

    def test_arithmetic(self):
        """Додавання, віднімання, множення."""
        a, b = Complex(1, 2), Complex(3, -1)
        self.assertEqual(a + b, Complex(4, 1))
        self.assertEqual(a - b, Complex(-2, 3))
        self.assertEqual(a * b, Complex(5, 5))

    def test_with_real_numbers(self):
        """Операції з дійсними числами з обох боків."""
        c = Complex(1, 2)
        self.assertEqual(c + 2, Complex(3, 2))
        self.assertEqual(2 + c, Complex(3, 2))
        self.assertEqual(5 - c, Complex(4, -2))
        self.assertEqual(2 * c, Complex(2, 4))
        self.assertEqual(Complex(2, 0), 2)

    def test_abs_conjugate(self):
        """Модуль і спряження."""
        self.assertEqual(abs(Complex(3, 4)), 5)
        self.assertEqual(Complex(1, 2).conjugate(), Complex(1, -2))

    def test_operands_unchanged(self):
        """Операнди не змінюються."""
        a = Complex(1, 1)
        _ = a + Complex(1, 1)
        self.assertEqual(a, Complex(1, 1))

    def test_str_and_invalid(self):
        """Подання та некоректні дані."""
        self.assertEqual(str(Complex(1, -2)), "1-2i")
        with self.assertRaises(ValueError):
            Complex("a")
        with self.assertRaises(TypeError):
            Complex(1, 1) + "x"


if __name__ == "__main__":
    unittest.main()
