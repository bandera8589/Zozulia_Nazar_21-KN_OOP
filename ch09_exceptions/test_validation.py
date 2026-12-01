"""Тести до задачі 9.2."""
import unittest

from ch09_exceptions.validation import (
    ValidationError, collect_errors, validate_user)

GOOD = {"name": "Іван", "age": 30, "email": "i@x.ua"}


class TestValidation(unittest.TestCase):
    """Тести валідації."""

    def test_valid_user(self):
        """Коректні дані проходять без помилок."""
        validate_user(GOOD)
        self.assertEqual(collect_errors(GOOD), [])

    def test_first_error_has_field(self):
        """validate_user() кидає помилку на першому полі."""
        with self.assertRaises(ValidationError) as ctx:
            validate_user({**GOOD, "name": " ", "age": -1})
        self.assertEqual(ctx.exception.field, "name")

    def test_collect_all(self):
        """collect_errors() повертає помилки всіх полів."""
        errors = collect_errors({"name": "", "age": 200, "email": "x"})
        self.assertEqual([e.field for e in errors],
                         ["name", "age", "email"])

    def test_age_boundaries(self):
        """Межі віку: 0 і 150 допустимі, 151 — ні."""
        for age, ok in ((0, True), (150, True), (151, False)):
            self.assertEqual(not collect_errors({**GOOD, "age": age}), ok)

    def test_missing_fields(self):
        """Порожній словник — помилки в усіх полях."""
        self.assertEqual(len(collect_errors({})), 3)


if __name__ == "__main__":
    unittest.main()
