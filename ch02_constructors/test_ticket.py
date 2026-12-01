"""Тести до задачі 2.6."""
import unittest

from ch02_constructors.ticket import Ticket


class TestTicket(unittest.TestCase):
    """Тести класу Ticket."""

    def setUp(self):
        """Скидає лічильник перед кожним тестом."""
        Ticket.reset()

    def test_ids_increase(self):
        """id унікальні та зростають."""
        a, b, c = Ticket(), Ticket(), Ticket()
        self.assertEqual((a.id, b.id, c.id), (1, 2, 3))

    def test_created(self):
        """created() повертає кількість квитків."""
        Ticket()
        Ticket()
        self.assertEqual(Ticket.created(), 2)

    def test_created_zero(self):
        """Граничний випадок: квитків ще немає."""
        self.assertEqual(Ticket.created(), 0)


if __name__ == "__main__":
    unittest.main()
