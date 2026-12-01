"""Задача 1.10: бібліотека книг."""
from ch01_classes.book import Book


class Library:
    """Бібліотека, що містить об'єкти Book."""

    def __init__(self):
        """Створює порожню бібліотеку."""
        self._books = []

    def add(self, book):
        """Додає книгу."""
        self._books.append(book)

    def find(self, author):
        """Повертає список книг автора."""
        return [b for b in self._books if b.author == author]

    def total_pages(self):
        """Повертає сумарну кількість сторінок."""
        return sum(b.pages for b in self._books)

    def longest(self):
        """Повертає найдовшу книгу (None, якщо бібліотека порожня)."""
        return max(self._books, key=lambda b: b.pages, default=None)


def demo():
    """Показує роботу двох бібліотек."""
    a, b = Library(), Library()
    a.add(Book("Кобзар", "Шевченко", 200))
    a.add(Book("Гайдамаки", "Шевченко", 150))
    print(len(a.find("Шевченко")), a.total_pages(), a.longest().title)
    print(b.longest())


if __name__ == "__main__":
    demo()
