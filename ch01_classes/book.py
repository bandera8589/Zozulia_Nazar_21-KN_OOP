"""Задача 1.4: книга."""


class Book:
    """Книга з назвою, автором, кількістю сторінок і поточною сторінкою."""

    def __init__(self, title, author, pages):
        """Створює непрочитану книгу."""
        if pages <= 0:
            raise ValueError("Кількість сторінок має бути додатною")
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    def read(self, n):
        """Читає n сторінок, але не далі останньої."""
        if n < 0:
            raise ValueError("Не можна прочитати від'ємну кількість")
        self.current_page = min(self.pages, self.current_page + n)

    def progress(self):
        """Повертає відсоток прочитаного."""
        return self.current_page / self.pages * 100

    def is_finished(self):
        """Повертає True, якщо книгу дочитано."""
        return self.current_page == self.pages


def demo():
    """Показує незалежність двох книг."""
    a = Book("Кобзар", "Шевченко", 200)
    b = Book("Лісова пісня", "Українка", 100)
    a.read(50)
    print(a.title, a.progress(), "%;", b.title, b.progress(), "%")


if __name__ == "__main__":
    demo()
