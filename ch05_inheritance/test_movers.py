"""Тести до задачі 5.7."""
import unittest

from ch05_inheritance.movers import Duck, Flyer, Walker, mro_names


class TestMovers(unittest.TestCase):
    """Тести множинного успадкування."""

    def test_duck_moves_all_ways(self):
        """Duck.move() повертає всі способи за MRO."""
        self.assertEqual(Duck().move(), ["летить", "пливе", "ходить"])

    def test_single_parent(self):
        """Окремий предок дає лише свій спосіб."""
        self.assertEqual(Walker().move(), ["ходить"])

    def test_mro(self):
        """Порядок MRO."""
        self.assertEqual(
            mro_names(Duck),
            ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"])

    def test_isinstance(self):
        """Качка є і літуном, і ходоком."""
        d = Duck()
        self.assertIsInstance(d, Flyer)
        self.assertIsInstance(d, Walker)
        self.assertNotIsInstance(Walker(), Flyer)


if __name__ == "__main__":
    unittest.main()
