"""«Магазин» — команди додавання/видалення з undo (Command)."""


class AddCommand:
    """Додає товар у кошик."""

    def __init__(self, cart, product):
        """Створює команду."""
        self._cart = cart
        self._product = product

    def execute(self):
        """Додає товар."""
        self._cart.add(self._product)

    def undo(self):
        """Видаляє доданий товар."""
        self._cart.remove(self._product)


class RemoveCommand(AddCommand):
    """Видаляє товар з кошика (обернена до AddCommand)."""

    def execute(self):
        """Видаляє товар."""
        self._cart.remove(self._product)

    def undo(self):
        """Повертає товар."""
        self._cart.add(self._product)


class History:
    """Invoker: виконує команди та скасовує їх."""

    def __init__(self):
        """Створює порожню історію."""
        self._done = []

    def execute(self, command):
        """Виконує команду й запам'ятовує її."""
        command.execute()
        self._done.append(command)

    def undo(self):
        """Скасовує останню команду; False, якщо історія порожня."""
        if not self._done:
            return False
        self._done.pop().undo()
        return True
