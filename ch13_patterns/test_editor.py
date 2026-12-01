"""Тести до задачі 13.8 (Command)."""
import unittest

from ch13_patterns.editor import (
    Command, DeleteCommand, InsertCommand, TextEditor)
from ch13_patterns.editor_history import History


class TestEditor(unittest.TestCase):
    """Тести команд і історії."""

    def setUp(self):
        """Готує редактор і історію."""
        self.editor = TextEditor("abc")
        self.history = History(self.editor)

    def test_execute_insert_delete(self):
        """Вставка й видалення."""
        self.history.execute(InsertCommand(3, "def"))
        self.history.execute(DeleteCommand(0, 2))
        self.assertEqual(self.editor.text, "cdef")

    def test_undo_redo_roundtrip(self):
        """undo повертає початковий текст, redo — результат."""
        self.history.execute(InsertCommand(1, "XX"))
        self.history.execute(DeleteCommand(0, 1))
        self.assertTrue(self.history.undo())
        self.assertTrue(self.history.undo())
        self.assertEqual(self.editor.text, "abc")
        self.assertTrue(self.history.redo())
        self.assertEqual(self.editor.text, "aXXbc")

    def test_empty_history(self):
        """Нічого скасовувати/повторювати — False."""
        self.assertFalse(self.history.undo())
        self.assertFalse(self.history.redo())

    def test_new_command_clears_redo(self):
        """Нова команда робить redo неможливим."""
        self.history.execute(InsertCommand(0, "x"))
        self.history.undo()
        self.history.execute(InsertCommand(0, "y"))
        self.assertFalse(self.history.redo())

    def test_failed_command_not_recorded(self):
        """Помилкова команда не потрапляє в історію."""
        with self.assertRaises(ValueError):
            self.history.execute(InsertCommand(10, "x"))
        with self.assertRaises(ValueError):
            self.history.execute(DeleteCommand(2, 5))
        self.assertFalse(self.history.undo())
        self.assertEqual(self.editor.text, "abc")

    def test_extension_new_command(self):
        """Нова команда без змін History."""
        class Upper(Command):
            """Перетворює текст у верхній регістр."""

            def execute(self, editor):
                """Запам'ятовує старий текст і змінює регістр."""
                self.old = editor.text
                editor.text = editor.text.upper()

            def undo(self, editor):
                """Повертає старий текст."""
                editor.text = self.old
        self.history.execute(Upper())
        self.assertEqual(self.editor.text, "ABC")
        self.history.undo()
        self.assertEqual(self.editor.text, "abc")


if __name__ == "__main__":
    unittest.main()
