"""Задача 12.3: Controller."""


class TodoList:
    """Модель списку справ: нічого не знає про інтерфейс."""

    def __init__(self):
        """Створює порожній список."""
        self._items = []

    def add(self, text):
        """Додає справу."""
        self._items.append([text, False])

    def done(self, number):
        """Позначає справу №number (з 1) виконаною; повертає її текст."""
        if not 1 <= number <= len(self._items):
            raise ValueError(f"Немає справи №{number}")
        self._items[number - 1][1] = True
        return self._items[number - 1][0]

    def lines(self):
        """Рядки «N. [ ] текст»."""
        return [f"{i}. [{'x' if done else ' '}] {text}"
                for i, (text, done) in enumerate(self._items, 1)]


class TodoController:
    """GRASP — Controller: приймає команди зовнішнього світу й
    делегує їх моделі, повертаючи текстову відповідь."""

    def __init__(self, model):
        """Приймає модель."""
        self._model = model

    def handle(self, command):
        """Виконує команду «add текст», «done N» або «list»."""
        name, _, argument = command.strip().partition(" ")
        if name == "add" and argument:
            self._model.add(argument)
            return f"Додано: {argument}"
        if name == "done":
            return self._done(argument)
        if name == "list" and not argument:
            return "\n".join(self._model.lines()) or "Список порожній"
        return "Невідома команда"

    def _done(self, argument):
        """Обробляє «done N» із перетворенням помилок на відповідь."""
        try:
            return f"Виконано: {self._model.done(int(argument))}"
        except ValueError as error:
            return f"Помилка: {error}"


def run_ui(controller, lines, out=print):
    """Тонкий UI: передає рядки контролеру й показує відповіді."""
    for line in lines:
        out(controller.handle(line))


def demo():
    """Показує сеанс."""
    run_ui(TodoController(TodoList()),
           ["add Купити хліб", "add Вивчити ООП", "done 1", "list"])


if __name__ == "__main__":
    demo()
