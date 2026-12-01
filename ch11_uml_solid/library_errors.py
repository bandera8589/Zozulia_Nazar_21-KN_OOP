"""Помилки бібліотеки (задача 11.1)."""


class LibraryError(Exception):
    """Базова помилка бібліотеки."""


class BookNotFoundError(LibraryError):
    """Такої книги немає у фонді."""


class BookUnavailableError(LibraryError):
    """Книгу вже видано."""


class MemberNotRegisteredError(LibraryError):
    """Читача не зареєстровано."""
