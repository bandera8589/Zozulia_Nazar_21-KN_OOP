"""Тести до задачі 7.5."""
import unittest

from ch07_abstraction.drawable import (
    Circle, Drawable, Invisible, Label, render_all)


class TestDrawable(unittest.TestCase):
    """Тести протоколу Drawable."""

    def test_no_inheritance_needed(self):
        """Класи не наслідують Drawable, але відповідають протоколу."""
        self.assertNotIn(Drawable, Circle.__mro__)
        self.assertIsInstance(Circle(), Drawable)
        self.assertIsInstance(Label("a"), Drawable)

    def test_not_matching(self):
        """Об'єкти без draw() не відповідають протоколу."""
        self.assertNotIsInstance(Invisible(), Drawable)
        self.assertNotIsInstance(42, Drawable)

    def test_render_all(self):
        """Малюється лише те, що відповідає протоколу."""
        items = [Circle(), Invisible(), Label("x"), None]
        self.assertEqual(render_all(items), ["○", "[x]"])

    def test_render_all_empty(self):
        """Порожній список."""
        self.assertEqual(render_all([]), [])


if __name__ == "__main__":
    unittest.main()
