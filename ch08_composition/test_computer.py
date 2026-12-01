"""Тести до задачі 8.2."""
import unittest

from ch08_composition.computer import Computer

CPU = ("Ryzen", "6 ядер", 7000)
RAM = ("Kingston", "16 ГБ", 2000)
DISK = ("Samsung", "512 ГБ", 2500)


class TestComputer(unittest.TestCase):
    """Тести комп'ютера."""

    def test_total_price(self):
        """Сума цін частин."""
        self.assertEqual(Computer(CPU, RAM, DISK).total_price(), 11500)

    def test_free_parts(self):
        """Граничний випадок: безкоштовні частини."""
        zero = ("x", "y", 0)
        self.assertEqual(Computer(zero, zero, zero).total_price(), 0)

    def test_spec(self):
        """Специфікація має по рядку на частину."""
        lines = Computer(CPU, RAM, DISK).spec().splitlines()
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], "CPU: Ryzen, 6 ядер")

    def test_invalid_price(self):
        """Від'ємна ціна частини відхиляється."""
        with self.assertRaises(ValueError):
            Computer(("a", "b", -1), RAM, DISK)


if __name__ == "__main__":
    unittest.main()
