"""Тести до задачі 3.10."""
import unittest

from ch03_encapsulation.email import Email


class TestEmail(unittest.TestCase):
    """Тести класу Email."""

    def test_user_and_domain(self):
        """Розбір адреси."""
        e = Email("ivan@example.com")
        self.assertEqual((e.user, e.domain), ("ivan", "example.com"))

    def test_setter_validates(self):
        """Нова адреса теж перевіряється, стара зберігається."""
        e = Email("a@b.com")
        with self.assertRaises(ValueError):
            e.address = "bad"
        self.assertEqual(e.address, "a@b.com")

    def test_invalid_addresses(self):
        """Типові некоректні адреси відхиляються."""
        bad = ["", "a", "a@b", "@b.com", "a@", "a@@b.com", "a@.com", "a@b."]
        for address in bad:
            with self.assertRaises(ValueError, msg=address):
                Email(address)

    def test_read_only_parts(self):
        """user і domain не можна присвоїти."""
        with self.assertRaises(AttributeError):
            Email("a@b.com").user = "x"


if __name__ == "__main__":
    unittest.main()
