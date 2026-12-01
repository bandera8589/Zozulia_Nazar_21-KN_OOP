"""Задача 2.6: квитки з автоматичним id."""


class Ticket:
    """Квиток; кожен новий об'єкт отримує унікальний зростаючий id."""

    _next_id = 1

    def __init__(self):
        """Присвоює наступний id."""
        self.id = Ticket._next_id
        Ticket._next_id += 1

    @classmethod
    def created(cls):
        """Повертає кількість створених квитків."""
        return cls._next_id - 1

    @classmethod
    def reset(cls):
        """Скидає лічильник (для тестів)."""
        cls._next_id = 1


def demo():
    """Створює три квитки."""
    Ticket.reset()
    tickets = [Ticket(), Ticket(), Ticket()]
    print([t.id for t in tickets], "Створено:", Ticket.created())


if __name__ == "__main__":
    demo()
