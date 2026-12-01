"""Invoker для патерна Command (задача 13.8)."""


class History:
    """Invoker: виконує команди та веде стеки undo/redo."""

    def __init__(self, editor):
        """Прив'язує історію до редактора."""
        self._editor = editor
        self._done = []
        self._undone = []

    def execute(self, command):
        """Виконує команду й очищає redo."""
        command.execute(self._editor)
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        """Скасовує останню команду; False, якщо нічого скасовувати."""
        if not self._done:
            return False
        command = self._done.pop()
        command.undo(self._editor)
        self._undone.append(command)
        return True

    def redo(self):
        """Повторює скасовану команду; False, якщо немає."""
        if not self._undone:
            return False
        command = self._undone.pop()
        command.execute(self._editor)
        self._done.append(command)
        return True
