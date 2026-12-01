"""Тести до задачі 4.7."""
import unittest

from ch04_magic_methods.playlist import Playlist


class TestPlaylist(unittest.TestCase):
    """Тести класу Playlist."""

    def setUp(self):
        """Готує плейлист із трьох пісень."""
        self.p = Playlist(["A", "B", "C"])

    def test_len_index_contains_iter(self):
        """len, індексація, in, for."""
        self.assertEqual(len(self.p), 3)
        self.assertEqual(self.p[-1], "C")
        self.assertIn("B", self.p)
        self.assertEqual(list(self.p), ["A", "B", "C"])

    def test_slice_returns_playlist(self):
        """Зріз повертає Playlist."""
        part = self.p[1:]
        self.assertIsInstance(part, Playlist)
        self.assertEqual(list(part), ["B", "C"])

    def test_bool(self):
        """Порожній плейлист хибний."""
        self.assertFalse(Playlist())
        self.assertTrue(self.p)

    def test_add_and_iadd(self):
        """Об'єднання створює новий об'єкт, += додає пісню."""
        q = self.p + Playlist(["D"])
        self.assertEqual(len(q), 4)
        self.assertEqual(len(self.p), 3)
        self.p += "E"
        self.assertEqual(self.p[3], "E")

    def test_invalid(self):
        """Несумісні типи й вихід за межі."""
        with self.assertRaises(TypeError):
            self.p + ["D"]
        with self.assertRaises(TypeError):
            self.p += 5
        with self.assertRaises(IndexError):
            self.p[10]


if __name__ == "__main__":
    unittest.main()
