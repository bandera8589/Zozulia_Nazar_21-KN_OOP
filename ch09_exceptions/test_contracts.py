"""Тести до задачі 9.7."""
import unittest

from ch09_exceptions.contracts import (
    ContractError, Stack, ensures, isqrt, requires)


class TestContracts(unittest.TestCase):
    """Тести контрактів."""

    def test_isqrt_values(self):
        """Правильні значення, зокрема межі (0, 1, повні квадрати)."""
        cases = {0: 0, 1: 1, 15: 3, 16: 4, 17: 4, 10 ** 12: 10 ** 6}
        for n, expected in cases.items():
            self.assertEqual(isqrt(n), expected)

    def test_isqrt_precondition(self):
        """Від'ємне n порушує передумову."""
        with self.assertRaises(ContractError):
            isqrt(-1)

    def test_stack_pop_precondition(self):
        """pop() порожнього стека порушує передумову."""
        s = Stack()
        with self.assertRaises(ContractError):
            s.pop()
        s.push(1)
        self.assertEqual(s.pop(), 1)

    def test_postcondition_catches_bug(self):
        """Післяумова ловить помилку в реалізації."""
        @ensures(lambda r, n: r * r <= n < (r + 1) ** 2, "корінь")
        def buggy(n):
            """Неправильний «корінь»."""
            return n // 2
        with self.assertRaises(ContractError):
            buggy(100)
        self.assertEqual(buggy(0), 0)

    def test_wraps_keeps_name(self):
        """Декоратори зберігають ім'я та docstring."""
        @requires(lambda x: True, "завжди")
        def sample(x):
            """Документація."""
            return x
        self.assertEqual((sample.__name__, sample.__doc__),
                         ("sample", "Документація."))


if __name__ == "__main__":
    unittest.main()
