"""Задача 3.4: пароль, що зберігається у вигляді хеша."""
import hashlib
import hmac
import secrets

MIN_LENGTH = 8
ITERATIONS = 100_000


class Password:
    """Зберігає сіль і хеш, а не сам пароль."""

    def __init__(self, password):
        """Створює об'єкт із початковим паролем."""
        self.set(password)

    def set(self, new):
        """Встановлює новий пароль (мінімум 8 символів)."""
        if len(new) < MIN_LENGTH:
            raise ValueError("Пароль має містити щонайменше 8 символів")
        self._salt = secrets.token_bytes(16)
        self._hash = self._make_hash(new)

    def check(self, candidate):
        """Перевіряє, чи збігається кандидат із паролем."""
        return hmac.compare_digest(self._hash, self._make_hash(candidate))

    def _make_hash(self, text):
        """Обчислює хеш тексту з сіллю."""
        data = text.encode("utf-8")
        return hashlib.pbkdf2_hmac("sha256", data, self._salt, ITERATIONS)


def demo():
    """Показує перевірку та неможливість прочитати пароль."""
    p = Password("secret123")
    print(p.check("secret123"), p.check("wrong"))
    print(hasattr(p, "password"), "secret123" in str(vars(p)))


if __name__ == "__main__":
    demo()
