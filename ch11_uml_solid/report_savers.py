"""Збереження звітів (задача 11.4)."""
from abc import ABC, abstractmethod
from pathlib import Path


class Saver(ABC):
    """Лише збереження тексту."""

    @abstractmethod
    def save(self, name, text):
        """Зберігає текст під ім'ям name."""


class MemorySaver(Saver):
    """Зберігає в пам'яті (для тестів)."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.saved = {}

    def save(self, name, text):
        """Запам'ятовує текст."""
        self.saved[name] = text


class FileSaver(Saver):
    """Зберігає у файл у заданій теці."""

    def __init__(self, directory):
        """Створює збирач для теки."""
        self._directory = Path(directory)

    def save(self, name, text):
        """Записує файл."""
        (self._directory / name).write_text(text, encoding="utf-8")
