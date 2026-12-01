"""Тести до задачі 2.8."""
import unittest

from ch02_constructors.person import Person


class TestPerson(unittest.TestCase):
    """Тести класу Person."""

    def test_from_full_name(self):
        """Розбір повного імені."""
        p = Person.from_full_name("Іван Коваль")
        self.assertEqual((p.first_name, p.last_name), ("Іван", "Коваль"))

    def test_full_name_and_initials(self):
        """Повне ім'я та ініціали."""
        p = Person("Іван", "Коваль")
        self.assertEqual(p.full_name(), "Іван Коваль")
        self.assertEqual(p.initials(), "І.К.")

    def test_extra_spaces(self):
        """Зайві пробіли між словами не заважають."""
        p = Person.from_full_name("  Іван   Коваль ")
        self.assertEqual(p.full_name(), "Іван Коваль")

    def test_invalid(self):
        """Некоректні рядки відхиляються."""
        for bad in ("Іван", "Іван Петрович Коваль", ""):
            with self.assertRaises(ValueError):
                Person.from_full_name(bad)
        with self.assertRaises(ValueError):
            Person(" ", "Коваль")


if __name__ == "__main__":
    unittest.main()
