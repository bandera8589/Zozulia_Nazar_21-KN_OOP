"""Тести до задачі 6.3."""
import unittest

from ch06_polymorphism.duck_typing import Duck, Person, Robot, Rock, chorus


class TestChorus(unittest.TestCase):
    """Тести функції chorus."""

    def test_collects_quotes(self):
        """Цитати збираються в порядку об'єктів."""
        self.assertEqual(chorus([Duck(), Robot(), Person()]),
                         ["Кря!", "Біп-буп.", "Привіт!"])

    def test_skips_objects_without_quote(self):
        """Об'єкти без quote() пропускаються."""
        self.assertEqual(chorus([Rock(), Duck(), 42, None]), ["Кря!"])

    def test_empty(self):
        """Порожній список."""
        self.assertEqual(chorus([]), [])

    def test_no_common_base(self):
        """Класи не мають спільного предка (крім object)."""
        self.assertEqual(Duck.__mro__[1:], (object,))
        self.assertEqual(Robot.__mro__[1:], (object,))

    def test_non_callable_quote_skipped(self):
        """Атрибут quote, що не є методом, ігнорується."""
        class Fake:
            """Об'єкт із атрибутом quote, що не є методом."""

            quote = "рядок"
        self.assertEqual(chorus([Fake()]), [])


if __name__ == "__main__":
    unittest.main()
