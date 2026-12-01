"""Тести до задачі 4.6."""
import unittest

from ch04_magic_methods.polynomial import Polynomial


class TestPolynomial(unittest.TestCase):
    """Тести класу Polynomial."""

    def test_str(self):
        """Формат виводу: пропуски, одиничні коефіцієнти, мінус."""
        self.assertEqual(str(Polynomial([1, 0, 2])), "1 + 2x^2")
        self.assertEqual(str(Polynomial([0, 1, 1])), "x + x^2")
        self.assertEqual(str(Polynomial([-1, -1, 3])), "-1 - x + 3x^2")
        self.assertEqual(str(Polynomial([0])), "0")

    def test_add_mul(self):
        """Додавання та множення."""
        p, q = Polynomial([1, 1]), Polynomial([1, -1])
        self.assertEqual(p + q, Polynomial([2]))
        self.assertEqual(p * q, Polynomial([1, 0, -1]))

    def test_call_and_degree(self):
        """Значення в точці та степінь (старші нулі відкидаються)."""
        p = Polynomial([1, 0, 2, 0])
        self.assertEqual(p(3), 19)
        self.assertEqual(p.degree, 2)

    def test_operands_unchanged(self):
        """Операнди не змінюються."""
        p = Polynomial([1, 2])
        _ = p * p
        self.assertEqual(p, Polynomial([1, 2]))

    def test_invalid(self):
        """Порожній список і несумісний тип."""
        with self.assertRaises(ValueError):
            Polynomial([])
        with self.assertRaises(TypeError):
            Polynomial([1]) + 5


if __name__ == "__main__":
    unittest.main()
