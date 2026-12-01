"""Тести до задачі 6.7."""
import unittest

from ch06_polymorphism.media import MediaQueue, Podcast, Song, Video


class TestMedia(unittest.TestCase):
    """Тести медіа та черги."""

    def test_play(self):
        """Кожен тип відтворюється по-своєму."""
        self.assertIn("пісня", Song("A", 10).play())
        self.assertIn("подкаст", Podcast("A", 10).play())
        self.assertIn("відео", Video("A", 10).play())

    def test_video_duration_includes_intro(self):
        """Відео має додаткову тривалість заставки."""
        self.assertEqual(Song("A", 10).duration(), 10)
        self.assertEqual(Video("A", 10).duration(), 15)

    def test_queue(self):
        """Загальна тривалість і відтворення по черзі."""
        q = MediaQueue()
        q.add(Song("A", 100))
        q.add(Video("B", 100))
        self.assertEqual(q.total_duration(), 205)
        self.assertEqual(len(q.play_all()), 2)
        self.assertIn("«A»", q.play_all()[0])

    def test_empty_queue(self):
        """Порожня черга."""
        q = MediaQueue()
        self.assertEqual((q.total_duration(), q.play_all()), (0, []))

    def test_invalid_duration(self):
        """Недодатна тривалість відхиляється."""
        with self.assertRaises(ValueError):
            Song("A", 0)


if __name__ == "__main__":
    unittest.main()
