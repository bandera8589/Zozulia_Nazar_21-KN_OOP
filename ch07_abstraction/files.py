"""Задача 7.10: інтерфейси Readable та Writable."""
from abc import ABC, abstractmethod


class Readable(ABC):
    """Інтерфейс читання."""

    @abstractmethod
    def read(self):
        """Повертає вміст."""


class Writable(ABC):
    """Інтерфейс запису."""

    @abstractmethod
    def write(self, text):
        """Дописує текст."""


class MemoryFile(Readable, Writable):
    """Файл у пам'яті: читання й запис."""

    def __init__(self, content=""):
        """Створює файл із початковим вмістом."""
        self._content = content

    def read(self):
        """Повертає вміст."""
        return self._content

    def write(self, text):
        """Дописує текст."""
        self._content += text


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, content):
        """Створює файл із вмістом."""
        self._content = content

    def read(self):
        """Повертає вміст."""
        return self._content


def copy(src, dst):
    """Копіює вміст src у dst; перевіряє інтерфейси (TypeError)."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело має бути Readable")
    if not isinstance(dst, Writable):
        raise TypeError("Ціль має бути Writable")
    dst.write(src.read())


def demo():
    """Показує копіювання та відмову для ReadOnlyFile."""
    src, dst = ReadOnlyFile("дані"), MemoryFile()
    copy(src, dst)
    print(dst.read())
    try:
        copy(dst, src)
    except TypeError as error:
        print("TypeError:", error)


if __name__ == "__main__":
    demo()
