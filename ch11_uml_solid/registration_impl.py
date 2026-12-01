"""Конкретні правила та фейки до задачі 11.10."""
from ch11_uml_solid.registration import (
    Notifier, RegistrationService, User, UserRepository, Validator)

MIN_AGE = 18


class NameRule(Validator):
    """Ім'я не порожнє."""

    def check(self, user):
        """Перевіряє ім'я."""
        return None if user.name.strip() else "Порожнє ім'я"


class EmailRule(Validator):
    """Email містить «@» і крапку в домені."""

    def check(self, user):
        """Перевіряє email."""
        _, _, domain = user.email.partition("@")
        return None if "." in domain else "Некоректний email"


class AgeRule(Validator):
    """Мінімальний вік."""

    def check(self, user):
        """Перевіряє вік."""
        return None if user.age >= MIN_AGE else "Занадто молодий"


class InMemoryUserRepository(UserRepository):
    """Сховище в пам'яті."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.users = {}

    def save(self, user):
        """Зберігає за email."""
        self.users[user.email] = user

    def find_by_email(self, email):
        """Шукає за email."""
        return self.users.get(email)


class FakeNotifier(Notifier):
    """Підставний сповіщувач."""

    def __init__(self):
        """Створює порожній журнал."""
        self.sent = []

    def send(self, user, message):
        """Записує повідомлення."""
        self.sent.append((user.email, message))


def demo():
    """Показує реєстрацію."""
    service = RegistrationService([NameRule(), EmailRule(), AgeRule()],
                                  InMemoryUserRepository(), FakeNotifier())
    print(service.register(User("Іван", "i@x.ua", 20)))
    try:
        service.register(User("", "bad", 10))
    except Exception as error:
        print(error)


if __name__ == "__main__":
    demo()
