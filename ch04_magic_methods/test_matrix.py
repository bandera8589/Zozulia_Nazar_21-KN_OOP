"""Тести до задачі 4.4."""
import unittest

from ch04_magic_methods.matrix import Matrix


class TestMatrix(unittest.TestCase):
    """Тести класу Matrix."""

    def setUp(self):
        """Готує дві матриці."""
        self.a = Matrix([[1, 2], [3, 4]])
        self.b = Matrix([[0, 1], [1, 0]])

    def test_add_and_scalar(self):
        """Додавання та множення на число (з обох боків)."""
        self.assertEqual(self.a + self.b, Matrix([[1, 3], [4, 4]]))
        self.assertEqual(self.a * 2, Matrix([[2, 4], [6, 8]]))
        self.assertEqual(2 * self.a, self.a * 2)

    def test_matrix_product(self):
        """Добуток матриць, зокрема прямокутних."""
        self.assertEqual(self.a * self.b, Matrix([[2, 1], [4, 3]]))
        row, col = Matrix([[1, 2, 3]]), Matrix([[1], [1], [1]])
        self.assertEqual(row * col, Matrix([[6]]))

    def test_getitem_and_operands_unchanged(self):
        """Індексація кортежем; операнди не змінюються."""
        self.assertEqual(self.a[1, 0], 3)
        _ = self.a + self.b
        self.assertEqual(self.a, Matrix([[1, 2], [3, 4]]))

    def test_size_checks(self):
        """Невідповідні розміри відхиляються."""
        with self.assertRaises(ValueError):
            self.a + Matrix([[1, 2, 3]])
        with self.assertRaises(ValueError):
            self.a * Matrix([[1, 2, 3]])

    def test_invalid_init_and_types(self):
        """Некоректна матриця та несумісний тип."""
        for bad in ([], [[]], [[1, 2], [3]]):
            with self.assertRaises(ValueError):
                Matrix(bad)
        with self.assertRaises(TypeError):
            self.a + 1

    def test_str(self):
        """Рядкове подання."""
        self.assertEqual(str(self.a), "1 2\n3 4")


if __name__ == "__main__":
    unittest.main()
