"""Тести до задачі 4.8."""
import unittest

from ch04_magic_methods.version import Version


class TestVersion(unittest.TestCase):
    """Тести класу Version."""

    def test_numeric_comparison(self):
        """1.2.10 більша за 1.2.9 (числово, не лексикографічно)."""
        self.assertGreater(Version("1.2.10"), Version("1.2.9"))
        self.assertLess(Version("1.9"), Version("1.10"))

    def test_trailing_zeros_equal(self):
        """1.2 і 1.2.0 рівні, хеші збігаються."""
        self.assertEqual(Version("1.2"), Version("1.2.0"))
        self.assertEqual(len({Version("1.2"), Version("1.2.0")}), 1)

    def test_sorted(self):
        """Список версій сортується через sorted()."""
        raw = ["1.10", "1.2", "1.2.10", "1.2.9", "0.9"]
        result = [str(v) for v in sorted(Version(t) for t in raw)]
        self.assertEqual(result, ["0.9", "1.2", "1.2.9", "1.2.10", "1.10"])

    def test_str_repr(self):
        """Рядкові подання."""
        self.assertEqual(str(Version("1.2.3")), "1.2.3")
        self.assertEqual(repr(Version("1.2.3")), "Version('1.2.3')")

    def test_invalid(self):
        """Некоректні рядки й несумісні типи."""
        for bad in ("", "1..2", "a.b", "1.2.x", "-1"):
            with self.assertRaises(ValueError):
                Version(bad)
        with self.assertRaises(TypeError):
            Version("1.0") < 1


if __name__ == "__main__":
    unittest.main()
