"""Тести до задачі 8.10."""
import unittest

from ch08_composition.playlist import Playlist, Song


class TestPlaylist(unittest.TestCase):
    """Тести копіювання плейлиста."""

    def setUp(self):
        """Готує плейлист з однією піснею."""
        self.original = Playlist([Song("A", "X")])

    def test_shallow_shares_songs(self):
        """Поверхнева копія ділить об'єкти Song з оригіналом."""
        shallow = self.original.shallow_copy()
        shallow.songs()[0].title = "B"
        self.assertEqual(self.original.songs()[0].title, "B")

    def test_deep_is_independent(self):
        """Глибока копія не залежить від оригіналу."""
        deep = self.original.deep_copy()
        deep.songs()[0].title = "B"
        self.assertEqual(self.original.songs()[0].title, "A")

    def test_shallow_has_own_list(self):
        """Але список у поверхневої копії власний."""
        shallow = self.original.shallow_copy()
        shallow.add(Song("C", "Y"))
        self.assertEqual(len(self.original.songs()), 1)
        self.assertIs(shallow.songs()[0], self.original.songs()[0])

    def test_empty(self):
        """Копії порожнього плейлиста."""
        empty = Playlist()
        self.assertEqual(empty.shallow_copy().songs(), ())
        self.assertEqual(empty.deep_copy().songs(), ())


if __name__ == "__main__":
    unittest.main()
