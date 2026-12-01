"""Моделі бібліотеки (задача 11.1)."""
from ch11_uml_solid.library_errors import BookUnavailableError


class Book:
    """Книга: назва, автор, наявність."""

    def __init__(self, title, author):
        """Створює книгу, що є в наявності."""
        self.title = title
        self.author = author
        self._available = True

    @property
    def available(self):
        """Чи є книга в наявності."""
        return self._available

    def take(self):
        """Видає книгу."""
        if not self._available:
            raise BookUnavailableError(f"«{self.title}» уже видано")
        self._available = False

    def give_back(self):
        """Приймає книгу назад."""
        self._available = True


class Member:
    """Читач."""

    def __init__(self, name):
        """Створює читача."""
        self.name = name


class Loan:
    """Позика: читач і книга (створюється лише бібліотекою)."""

    def __init__(self, member, book):
        """Створює позику."""
        self.member = member
        self.book = book
