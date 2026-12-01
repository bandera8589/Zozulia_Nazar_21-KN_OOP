"""Тести до задачі 8.3."""
import unittest

from ch08_composition.library import Book, Library, Reader


class TestLibrary(unittest.TestCase):
    """Тести агрегації."""

    def setUp(self):
        """Готує бібліотеку з однією книгою та читача."""
        self.book = Book("Кобзар")
        self.lib = Library()
        self.lib.add(self.book)
        self.reader = Reader("Іван")

    def test_borrow_moves_book(self):
        """Книга переходить від бібліотеки до читача."""
        self.reader.borrow(self.lib, "Кобзар")
        self.assertEqual(self.lib.titles(), [])
        self.assertEqual(self.reader.books, [self.book])

    def test_give_back(self):
        """Повернення книги."""
        self.reader.borrow(self.lib, "Кобзар")
        self.reader.give_back(self.lib, "Кобзар")
        self.assertEqual(self.lib.titles(), ["Кобзар"])
        self.assertEqual(self.reader.books, [])

    def test_books_outlive_library(self):
        """Після знищення бібліотеки книги існують."""
        self.reader.borrow(self.lib, "Кобзар")
        del self.lib
        self.assertEqual(self.reader.books[0].title, "Кобзар")

    def test_missing(self):
        """Відсутні книги: KeyError."""
        with self.assertRaises(KeyError):
            self.reader.borrow(self.lib, "Немає")
        with self.assertRaises(KeyError):
            self.reader.give_back(self.lib, "Немає")


if __name__ == "__main__":
    unittest.main()
