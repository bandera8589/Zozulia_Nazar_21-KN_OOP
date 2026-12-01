"""Задача 8.3: агрегація — бібліотека, книги, читач."""


class Book:
    """Книга існує незалежно від бібліотеки та читача."""

    def __init__(self, title):
        """Створює книгу."""
        self.title = title


class Library:
    """Бібліотека. Зв'язок із Book — агрегація: книги створюються
    окремо, бібліотека лише зберігає посилання на них."""

    def __init__(self):
        """Створює порожню бібліотеку."""
        self._books = {}

    def add(self, book):
        """Додає книгу до фонду."""
        self._books[book.title] = book

    def titles(self):
        """Назви книг, що є в бібліотеці."""
        return list(self._books)

    def take(self, title):
        """Віддає книгу (KeyError, якщо її немає)."""
        return self._books.pop(title)


class Reader:
    """Читач."""

    def __init__(self, name):
        """Створює читача без книг."""
        self.name = name
        self.books = []

    def borrow(self, library, title):
        """Переносить книгу з бібліотеки до читача."""
        self.books.append(library.take(title))

    def give_back(self, library, title):
        """Повертає книгу до бібліотеки."""
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                library.add(book)
                return
        raise KeyError(f"У читача немає книги {title!r}")


def demo():
    """Показує, що книги живуть після знищення бібліотеки."""
    book = Book("Кобзар")
    lib = Library()
    lib.add(book)
    reader = Reader("Іван")
    reader.borrow(lib, "Кобзар")
    del lib
    print(reader.books[0] is book, book.title)


if __name__ == "__main__":
    demo()
