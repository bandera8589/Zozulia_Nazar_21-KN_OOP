"""Задача 13.8: патерн Command (з undo/redo)."""
from abc import ABC, abstractmethod

from ch13_patterns.editor_history import History


class TextEditor:
    """Receiver: редактор тексту."""

    def __init__(self, text=""):
        """Створює редактор із початковим текстом."""
        self.text = text


class Command(ABC):
    """Команда, що вміє виконатись і скасуватись."""

    @abstractmethod
    def execute(self, editor):
        """Виконує команду."""

    @abstractmethod
    def undo(self, editor):
        """Скасовує команду."""


class InsertCommand(Command):
    """Вставка тексту в позицію."""

    def __init__(self, pos, text):
        """Створює команду вставки."""
        self.pos = pos
        self.text = text

    def execute(self, editor):
        """Вставляє текст; позиція поза межами — ValueError."""
        if not 0 <= self.pos <= len(editor.text):
            raise ValueError("Позиція поза межами тексту")
        head, tail = editor.text[:self.pos], editor.text[self.pos:]
        editor.text = head + self.text + tail

    def undo(self, editor):
        """Видаляє вставлений текст."""
        end = self.pos + len(self.text)
        editor.text = editor.text[:self.pos] + editor.text[end:]


class DeleteCommand(Command):
    """Видалення фрагмента."""

    def __init__(self, pos, length):
        """Створює команду видалення."""
        self.pos = pos
        self.length = length
        self._removed = ""

    def execute(self, editor):
        """Видаляє фрагмент; некоректний діапазон — ValueError."""
        end = self.pos + self.length
        if self.pos < 0 or self.length <= 0 or end > len(editor.text):
            raise ValueError("Некоректний діапазон видалення")
        self._removed = editor.text[self.pos:end]
        editor.text = editor.text[:self.pos] + editor.text[end:]

    def undo(self, editor):
        """Повертає видалений фрагмент."""
        head, tail = editor.text[:self.pos], editor.text[self.pos:]
        editor.text = head + self._removed + tail


def demo():
    """Показує undo/redo."""
    editor = TextEditor("Привіт")
    history = History(editor)
    history.execute(InsertCommand(6, ", світе"))
    history.execute(DeleteCommand(0, 2))
    print(editor.text)
    history.undo()
    history.undo()
    history.redo()
    print(editor.text)


if __name__ == "__main__":
    demo()
