"""Тести до задачі 9.9."""
import unittest

from ch09_exceptions.result import Result, parse_int, safe_div


class TestResult(unittest.TestCase):
    """Тести Result."""

    def test_ok(self):
        """Успішний результат."""
        r = Result.ok(5)
        self.assertTrue(r.is_ok())
        self.assertEqual((r.unwrap(), r.unwrap_or(0)), (5, 5))

    def test_err(self):
        """Помилковий результат: unwrap кидає, unwrap_or — значення."""
        r = Result.err(ValueError("x"))
        self.assertFalse(r.is_ok())
        self.assertEqual(r.unwrap_or(7), 7)
        with self.assertRaises(ValueError):
            r.unwrap()

    def test_err_with_message(self):
        """Помилка-рядок перетворюється на RuntimeError."""
        with self.assertRaises(RuntimeError):
            Result.err("щось не так").unwrap()

    def test_map(self):
        """map застосовується до ok і пропускає err."""
        self.assertEqual(Result.ok(2).map(lambda x: x + 1).unwrap(), 3)
        err = Result.err(ValueError())
        self.assertIs(err.map(lambda x: x + 1), err)

    def test_safe_div_and_parse_int(self):
        """Функції повертають Result замість винятків."""
        self.assertEqual(safe_div(6, 3).unwrap(), 2)
        self.assertFalse(safe_div(1, 0).is_ok())
        self.assertEqual(parse_int(" 42 ").unwrap(), 42)
        self.assertFalse(parse_int("abc").is_ok())

    def test_chain(self):
        """Ланцюжок parse_int → map."""
        r = parse_int("10").map(lambda x: x * 2)
        self.assertEqual(repr(r), "Result.ok(20)")
        self.assertEqual(parse_int("x").map(lambda x: x * 2).unwrap_or(-1),
                         -1)


if __name__ == "__main__":
    unittest.main()
