"""Задача 11.1: реалізація за діаграмою класів (бібліотека)."""
from ch11_uml_solid.library_errors import (
    BookNotFoundError, LibraryError, MemberNotRegisteredError)
from ch11_uml_solid.library_models import Book, Loan, Member


class Library:
    """Бібліотека: агрегує книги й читачів, володіє журналом позик
    (композиція з Loan)."""

    def __init__(self):
        """Створює порожню бібліотеку."""
        self._books = {}
        self._members = []
        self._loans = []

    def add_book(self, book):
        """Додає книгу до фонду."""
        self._books[book.title] = book

    def register(self, member):
        """Реєструє читача."""
        self._members.append(member)

    def lend(self, member, title):
        """Видає книгу читачеві й записує позику в журнал."""
        if member not in self._members:
            raise MemberNotRegisteredError(member.name)
        if title not in self._books:
            raise BookNotFoundError(title)
        book = self._books[title]
        book.take()
        loan = Loan(member, book)
        self._loans.append(loan)
        return loan

    def return_book(self, loan):
        """Приймає книгу за позикою."""
        if loan not in self._loans:
            raise LibraryError("Невідома позика")
        loan.book.give_back()
        self._loans.remove(loan)

    def loans(self):
        """Поточні позики (кортеж)."""
        return tuple(self._loans)


def demo():
    """Показує видачу й повернення."""
    lib, ivan = Library(), Member("Іван")
    lib.add_book(Book("Кобзар", "Шевченко"))
    lib.register(ivan)
    loan = lib.lend(ivan, "Кобзар")
    print(loan.book.available, len(lib.loans()))
    lib.return_book(loan)
    print(loan.book.available, len(lib.loans()))


if __name__ == "__main__":
    demo()
