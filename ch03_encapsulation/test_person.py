"""Тести до задачі 3.3."""
import unittest

from ch03_encapsulation.person import Person


class TestPerson(unittest.TestCase):
    """Тести класу Person."""

    def test_name_stripped(self):
        """Пробіли по краях імені відкидаються."""
        self.assertEqual(Person("  Іван ", 20).name, "Іван")

    def test_is_adult_boundary(self):
        """17 — неповнолітній, 18 — повнолітній."""
        self.assertFalse(Person("A", 17).is_adult)
        self.assertTrue(Person("A", 18).is_adult)

    def test_age_bounds(self):
        """Межі 0 і 150 допустимі."""
        self.assertEqual(Person("A", 0).age, 0)
        self.assertEqual(Person("A", 150).age, 150)

    def test_invalid(self):
        """Некоректні значення відхиляються."""
        for age in (-1, 151):
            with self.assertRaises(ValueError):
                Person("A", age)
        with self.assertRaises(ValueError):
            Person("   ", 20)

    def test_is_adult_read_only(self):
        """is_adult не можна присвоїти."""
        with self.assertRaises(AttributeError):
            Person("A", 20).is_adult = False


if __name__ == "__main__":
    unittest.main()
