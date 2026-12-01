"""Тести до задачі 3.4."""
import unittest

from ch03_encapsulation.password import Password


class TestPassword(unittest.TestCase):
    """Тести класу Password."""

    def test_check(self):
        """Правильний і неправильний пароль."""
        p = Password("secret123")
        self.assertTrue(p.check("secret123"))
        self.assertFalse(p.check("secret124"))

    def test_set_replaces(self):
        """Після set працює лише новий пароль."""
        p = Password("secret123")
        p.set("newpass456")
        self.assertFalse(p.check("secret123"))
        self.assertTrue(p.check("newpass456"))

    def test_min_length_boundary(self):
        """8 символів дозволено, 7 — ні."""
        Password("12345678")
        with self.assertRaises(ValueError):
            Password("1234567")

    def test_password_not_stored(self):
        """Пароль не зберігається у відкритому вигляді."""
        p = Password("secret123")
        self.assertNotIn("secret123", repr(vars(p)))
        self.assertFalse(hasattr(p, "password"))

    def test_same_password_different_hash(self):
        """Завдяки солі хеші однакових паролів різні."""
        a, b = Password("secret123"), Password("secret123")
        self.assertNotEqual(a._hash, b._hash)


if __name__ == "__main__":
    unittest.main()
