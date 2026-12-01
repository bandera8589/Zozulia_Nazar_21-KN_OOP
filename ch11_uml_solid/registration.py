"""Задача 11.10 (SOLID): сервіс реєстрації користувача."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """Користувач."""

    name: str
    email: str
    age: int


class RegistrationError(Exception):
    """Реєстрацію відхилено; errors — перелік причин."""

    def __init__(self, errors):
        """Зберігає причини."""
        super().__init__("; ".join(errors))
        self.errors = errors


class Validator(ABC):
    """Правило перевірки користувача."""

    @abstractmethod
    def check(self, user):
        """Повертає текст помилки або None, якщо все гаразд."""


class UserRepository(ABC):
    """Абстракція сховища користувачів."""

    @abstractmethod
    def save(self, user):
        """Зберігає користувача."""

    @abstractmethod
    def find_by_email(self, email):
        """Повертає користувача за email або None."""


class Notifier(ABC):
    """Абстракція сповіщувача."""

    @abstractmethod
    def send(self, user, message):
        """Надсилає повідомлення користувачеві."""


class RegistrationService:
    """Не знає конкретних правил, сховища чи каналу сповіщень."""

    def __init__(self, validators, repository, notifier):
        """Приймає правила та залежності (ін'єкція)."""
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user):
        """Перевіряє, зберігає й сповіщає; інакше RegistrationError."""
        checks = (v.check(user) for v in self._validators)
        errors = [message for message in checks if message]
        if self._repository.find_by_email(user.email):
            errors.append("Email уже зайнятий")
        if errors:
            raise RegistrationError(errors)
        self._repository.save(user)
        self._notifier.send(user, "Ласкаво просимо!")
        return user
