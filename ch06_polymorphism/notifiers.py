"""Задача 6.2: система сповіщень."""

SMS_LIMIT = 20


class Notifier:
    """Базовий відправник сповіщень."""

    def send(self, to, text):
        """Повертає рядок надісланого повідомлення."""
        raise NotImplementedError


class EmailNotifier(Notifier):
    """Лист електронною поштою."""

    def send(self, to, text):
        """Надсилає лист."""
        return f"EMAIL to {to}: {text}"


class SmsNotifier(Notifier):
    """SMS (текст обрізається до 20 символів)."""

    def send(self, to, text):
        """Надсилає SMS із обрізаним текстом."""
        return f"SMS to {to}: {text[:SMS_LIMIT]}"


class PushNotifier(Notifier):
    """Push-сповіщення."""

    def send(self, to, text):
        """Надсилає push."""
        return f"PUSH to {to}: {text}"


def broadcast(notifiers, to, text):
    """Надсилає повідомлення всіма способами; повертає список надісланого."""
    return [n.send(to, text) for n in notifiers]


def demo():
    """Показує розсилку різними каналами."""
    channels = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    for line in broadcast(channels, "Іван", "Нова версія вже доступна всім"):
        print(line)


if __name__ == "__main__":
    demo()
