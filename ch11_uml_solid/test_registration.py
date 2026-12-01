"""Тести до задачі 11.10 (на фейках)."""
import unittest

from ch11_uml_solid.registration import (
    RegistrationError, RegistrationService, User, Validator)
from ch11_uml_solid.registration_impl import (
    AgeRule, EmailRule, FakeNotifier, InMemoryUserRepository, NameRule)

GOOD = User("Іван", "i@x.ua", 20)


class TestRegistration(unittest.TestCase):
    """Тести сервісу реєстрації."""

    def setUp(self):
        """Готує сервіс із фейками."""
        self.repo = InMemoryUserRepository()
        self.notifier = FakeNotifier()
        self.rules = [NameRule(), EmailRule(), AgeRule()]
        self.service = RegistrationService(
            self.rules, self.repo, self.notifier)

    def test_success(self):
        """Валідний користувач зберігається й отримує сповіщення."""
        self.service.register(GOOD)
        self.assertEqual(self.repo.users, {"i@x.ua": GOOD})
        self.assertEqual(self.notifier.sent,
                         [("i@x.ua", "Ласкаво просимо!")])

    def test_all_errors_collected(self):
        """Помилки всіх правил збираються разом; нічого не зберігається."""
        with self.assertRaises(RegistrationError) as ctx:
            self.service.register(User(" ", "bad", 10))
        self.assertEqual(len(ctx.exception.errors), 3)
        self.assertEqual((self.repo.users, self.notifier.sent), ({}, []))

    def test_duplicate_email(self):
        """Повторна реєстрація з тим самим email відхиляється."""
        self.service.register(GOOD)
        with self.assertRaises(RegistrationError):
            self.service.register(User("Інший", "i@x.ua", 30))

    def test_new_rule_without_changing_service(self):
        """Нове правило додається без змін сервісу."""
        class UaDomainRule(Validator):
            """Лише домени .ua."""

            def check(self, user):
                """Перевіряє домен."""
                return None if user.email.endswith(".ua") else "Не .ua"
        service = RegistrationService(
            [*self.rules, UaDomainRule()], self.repo, self.notifier)
        with self.assertRaises(RegistrationError):
            service.register(User("Іван", "i@x.com", 20))

    def test_age_boundary(self):
        """Межа віку: 18 дозволено, 17 — ні."""
        self.service.register(User("А", "a@x.ua", 18))
        with self.assertRaises(RegistrationError):
            self.service.register(User("Б", "b@x.ua", 17))


if __name__ == "__main__":
    unittest.main()
