"""Тести до задачі 6.2."""
import unittest

from ch06_polymorphism.notifiers import (
    EmailNotifier, Notifier, PushNotifier, SmsNotifier, broadcast)


class TestNotifiers(unittest.TestCase):
    """Тести відправників."""

    def test_each_channel(self):
        """Кожен канал формує своє повідомлення."""
        self.assertEqual(EmailNotifier().send("a", "hi"), "EMAIL to a: hi")
        self.assertEqual(PushNotifier().send("a", "hi"), "PUSH to a: hi")

    def test_sms_truncates(self):
        """SMS обрізає текст до 20 символів; ровно 20 — без змін."""
        sms = SmsNotifier()
        self.assertEqual(sms.send("a", "x" * 30), "SMS to a: " + "x" * 20)
        self.assertEqual(sms.send("a", "y" * 20), "SMS to a: " + "y" * 20)

    def test_broadcast(self):
        """Розсилка по списку різних відправників."""
        result = broadcast([EmailNotifier(), SmsNotifier()], "a", "hi")
        self.assertEqual(result, ["EMAIL to a: hi", "SMS to a: hi"])

    def test_broadcast_empty(self):
        """Порожній список відправників."""
        self.assertEqual(broadcast([], "a", "hi"), [])

    def test_base_not_implemented(self):
        """Базовий клас не вміє надсилати."""
        with self.assertRaises(NotImplementedError):
            Notifier().send("a", "b")


if __name__ == "__main__":
    unittest.main()
