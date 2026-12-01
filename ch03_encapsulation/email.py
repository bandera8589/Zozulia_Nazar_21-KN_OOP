"""Задача 3.10: адреса електронної пошти."""


class Email:
    """Адреса з валідацією; user і domain — лише читання."""

    def __init__(self, address):
        """Створює адресу."""
        self.address = address

    @property
    def address(self):
        """Повна адреса."""
        return self._address

    @address.setter
    def address(self, value):
        """Встановлює адресу після перевірки."""
        if not self._is_valid(value):
            raise ValueError(f"Некоректна адреса: {value!r}")
        self._address = value

    @property
    def user(self):
        """Частина до «@» (лише читання)."""
        return self._address.split("@")[0]

    @property
    def domain(self):
        """Частина після «@» (лише читання)."""
        return self._address.split("@")[1]

    @staticmethod
    def _is_valid(value):
        """Одна «@», непорожні частини, крапка всередині домену."""
        if value.count("@") != 1:
            return False
        user, domain = value.split("@")
        inner_dot = "." in domain.strip(".")
        return bool(user) and bool(domain) and inner_dot


def demo():
    """Показує розбір адреси."""
    e = Email("ivan@example.com")
    print(e.user, e.domain)


if __name__ == "__main__":
    demo()
