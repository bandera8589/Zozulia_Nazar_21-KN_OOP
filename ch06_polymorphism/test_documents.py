"""Тести до задачі 6.9."""
import unittest

from ch06_polymorphism.documents import Html, Markdown, PlainText

CONTENT = [("heading", "Звіт"), ("paragraph", "Текст"), ("list", ["a", "b"])]


class TestDocuments(unittest.TestCase):
    """Тести рендерерів."""

    def test_plain(self):
        """Простий текст."""
        self.assertEqual(PlainText().render(CONTENT),
                         "ЗВІТ\nТекст\n- a\n- b")

    def test_markdown(self):
        """Markdown."""
        self.assertEqual(Markdown().render(CONTENT),
                         "# Звіт\nТекст\n* a\n* b")

    def test_html(self):
        """HTML."""
        self.assertEqual(
            Html().render(CONTENT),
            "<h1>Звіт</h1>\n<p>Текст</p>\n<ul><li>a</li><li>b</li></ul>")

    def test_html_escapes(self):
        """HTML екранує спецсимволи."""
        self.assertEqual(Html().render([("paragraph", "<b>")]),
                         "<p>&lt;b&gt;</p>")

    def test_empty_and_unknown(self):
        """Порожній набір елементів і невідомий вид."""
        self.assertEqual(Markdown().render([]), "")
        with self.assertRaises(ValueError):
            Markdown().render([("image", "x")])


if __name__ == "__main__":
    unittest.main()
