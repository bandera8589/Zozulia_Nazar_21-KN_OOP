"""Перевірки до задачі 12.3 (через assert)."""
import unittest

from ch12_grasp.todo import TodoController, TodoList, run_ui


def make():
    """Створює контролер із порожньою моделлю."""
    return TodoController(TodoList())


class TestTodo(unittest.TestCase):
    """Перевірки Controller."""

    def test_add_done_list(self):
        """Повний сценарій команд."""
        c = make()
        assert c.handle("add Хліб") == "Додано: Хліб"
        assert c.handle("done 1") == "Виконано: Хліб"
        assert c.handle("list") == "1. [x] Хліб"

    def test_empty_and_unknown(self):
        """Порожній список і невідома команда."""
        c = make()
        assert c.handle("list") == "Список порожній"
        assert c.handle("fly") == "Невідома команда"
        assert c.handle("add") == "Невідома команда"

    def test_errors_become_answers(self):
        """Помилки моделі перетворюються на текстові відповіді."""
        c = make()
        assert c.handle("done 5").startswith("Помилка:")
        assert c.handle("done abc").startswith("Помилка:")

    def test_ui_has_no_logic(self):
        """UI лише передає рядки й виводить відповіді."""
        output = []
        run_ui(make(), ["add A", "list"], out=output.append)
        assert output == ["Додано: A", "1. [ ] A"]


if __name__ == "__main__":
    unittest.main()
