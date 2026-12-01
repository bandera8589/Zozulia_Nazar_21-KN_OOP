"""Тести до задачі 11.1."""
import unittest

from ch11_uml_solid.library import Library
from ch11_uml_solid.library_models import Book, Member
from ch11_uml_solid.library_errors import (
    BookNotFoundError, BookUnavailableError, LibraryError,
    MemberNotRegisteredError)


class TestLibrary(unittest.TestCase):
    """Тести бібліотеки."""

    def setUp(self):
        """Готує бібліотеку з книгою та зареєстрованим читачем."""
        self.lib = Library()
        self.book = Book("Кобзар", "Шевченко")
        self.ivan = Member("Іван")
        self.lib.add_book(self.book)
        self.lib.register(self.ivan)

    def test_lend_and_return(self):
        """Видача робить книгу недоступною, повернення — доступною."""
        loan = self.lib.lend(self.ivan, "Кобзар")
        self.assertFalse(self.book.available)
        self.assertEqual(self.lib.loans(), (loan,))
        self.lib.return_book(loan)
        self.assertTrue(self.book.available)
        self.assertEqual(self.lib.loans(), ())

    def test_cannot_lend_twice(self):
        """Вдруге видати ту саму книгу не можна."""
        self.lib.lend(self.ivan, "Кобзар")
        other = Member("Олена")
        self.lib.register(other)
        with self.assertRaises(BookUnavailableError):
            self.lib.lend(other, "Кобзар")

    def test_unknown_book_and_member(self):
        """Немає книги / читач не зареєстрований."""
        with self.assertRaises(BookNotFoundError):
            self.lib.lend(self.ivan, "Невідома")
        with self.assertRaises(MemberNotRegisteredError):
            self.lib.lend(Member("Хтось"), "Кобзар")

    def test_return_unknown_loan(self):
        """Повернення чужої позики відхиляється."""
        loan = self.lib.lend(self.ivan, "Кобзар")
        self.lib.return_book(loan)
        with self.assertRaises(LibraryError):
            self.lib.return_book(loan)


if __name__ == "__main__":
    unittest.main()
