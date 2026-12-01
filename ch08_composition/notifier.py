"""Задача 8.7: ін'єкція залежності (Notifier ← Transport)."""
from abc import ABC, abstractmethod


class Transport(ABC):
    """Інтерфейс транспорту повідомлень."""

    @abstractmethod
    def send(self, to, text):
        """Надсилає повідомлення."""


class SmtpTransport(Transport):
    """Імітація SMTP: формує лист (без реальної мережі)."""

    def __init__(self, host):
        """Створює транспорт для SMTP-сервера."""
        self.host = host

    def send(self, to, text):
        """Повертає рядок про надісланий лист."""
        return f"SMTP[{self.host}] -> {to}: {text}"


class FakeTransport(Transport):
    """Тестовий транспорт: запам'ятовує повідомлення."""

    def __init__(self):
        """Створює порожній журнал."""
        self.sent = []

    def send(self, to, text):
        """Записує повідомлення в журнал."""
        self.sent.append((to, text))
        return None


class Notifier:
    """Сповіщувач. Транспорт отримує ззовні (ін'єкція в конструкторі),
    а не створює сам."""

    def __init__(self, transport):
        """Приймає будь-який Transport."""
        self._transport = transport

    def notify(self, to, text):
        """Надсилає сповіщення через транспорт."""
        if not text:
            raise ValueError("Текст сповіщення порожній")
        return self._transport.send(to, text)


def demo():
    """Показує підміну транспорту."""
    smtp = SmtpTransport("mail.example.com")
    print(Notifier(smtp).notify("a@b.c", "Привіт"))
    fake = FakeTransport()
    Notifier(fake).notify("a@b.c", "Привіт")
    print(fake.sent)


if __name__ == "__main__":
    demo()
