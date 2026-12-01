"""Розширення задачі 12.6: Group додано без змін tickets.total()."""
from ch12_grasp.tickets import Ticket


class Group(Ticket):
    """Група з size осіб: знижка 10 %."""

    def __init__(self, size):
        """Створює групу не менше ніж з однієї особи."""
        if size < 1:
            raise ValueError("У групі має бути хоча б одна особа")
        self.size = size

    def price(self, base):
        """Ціна для всієї групи зі знижкою 10 %."""
        return self.size * base * 0.9
