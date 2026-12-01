"""Тести до задачі 6.5."""
import unittest

from ch06_polymorphism.formatters import (
    CensorFormatter, Pipeline, ReverseFormatter, TrimFormatter,
    UpperFormatter)


class TestFormatters(unittest.TestCase):
    """Тести форматувальників."""

    def test_single_formatters(self):
        """Кожен форматувальник окремо."""
        self.assertEqual(UpperFormatter().format("ab"), "AB")
        self.assertEqual(ReverseFormatter().format("abc"), "cba")
        self.assertEqual(TrimFormatter().format("  a "), "a")

    def test_censor(self):
        """Цензура без урахування регістру."""
        c = CensorFormatter(["лихо", "Біда"])
        self.assertEqual(c.format("Лихо та біда тут"), "**** та **** тут")

    def test_pipeline_order(self):
        """Порядок застосування має значення."""
        a = Pipeline([TrimFormatter(), ReverseFormatter()]).run(" ab ")
        b = Pipeline([ReverseFormatter(), TrimFormatter()]).run(" ab ")
        self.assertEqual((a, b), ("ba", "ba"))
        c = Pipeline([CensorFormatter(["x"]), UpperFormatter()]).run("x y")
        self.assertEqual(c, "* Y")

    def test_empty_pipeline_and_string(self):
        """Порожній конвеєр і порожній рядок."""
        self.assertEqual(Pipeline([]).run("abc"), "abc")
        self.assertEqual(Pipeline([UpperFormatter()]).run(""), "")


if __name__ == "__main__":
    unittest.main()
