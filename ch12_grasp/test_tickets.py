"""Перевірки до задачі 12.6 (через assert)."""
import unittest

from ch12_grasp.group_ticket import Group
from ch12_grasp.tickets import Adult, Child, Senior, total


class TestTickets(unittest.TestCase):
    """Перевірки Polymorphism."""

    def test_total_mixed(self):
        """Сума різних типів квитків."""
        assert total([Adult(), Child(), Senior()], 100) == 220

    def test_group_without_changing_total(self):
        """Group працює через ту саму total()."""
        assert total([Group(10)], 100) == 900
        assert total([Adult(), Group(2)], 100) == 280

    def test_empty_and_invalid(self):
        """Порожній список — 0; некоректні дані — ValueError."""
        assert total([], 100) == 0
        for action in (lambda: total([Adult()], -1), lambda: Group(0)):
            try:
                action()
            except ValueError:
                continue
            raise AssertionError("очікувався ValueError")


if __name__ == "__main__":
    unittest.main()
