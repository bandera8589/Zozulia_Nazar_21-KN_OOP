"""Тести до задачі 8.7."""
import unittest

from ch08_composition.notifier import (
    FakeTransport, Notifier, SmtpTransport, Transport)


class TestNotifier(unittest.TestCase):
    """Тести сповіщувача з підміною транспорту."""

    def test_fake_transport_receives_message(self):
        """Підроблений транспорт приймає повідомлення без мережі."""
        fake = FakeTransport()
        Notifier(fake).notify("a", "hi")
        self.assertEqual(fake.sent, [("a", "hi")])

    def test_real_transport_swappable(self):
        """Будь-який Transport підходить."""
        result = Notifier(SmtpTransport("h")).notify("a", "hi")
        self.assertEqual(result, "SMTP[h] -> a: hi")

    def test_empty_text(self):
        """Порожній текст відхиляється, транспорт не викликається."""
        fake = FakeTransport()
        with self.assertRaises(ValueError):
            Notifier(fake).notify("a", "")
        self.assertEqual(fake.sent, [])

    def test_transport_is_abstract(self):
        """Transport() створити не можна."""
        with self.assertRaises(TypeError):
            Transport()


if __name__ == "__main__":
    unittest.main()
