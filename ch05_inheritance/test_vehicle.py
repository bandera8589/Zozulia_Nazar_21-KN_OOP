"""Тести до задачі 5.2."""
import unittest

from ch05_inheritance.vehicle import Bike, Car, Truck, Vehicle


class TestVehicle(unittest.TestCase):
    """Тести ієрархії Vehicle."""

    def test_wheels(self):
        """Кількість коліс у нащадків."""
        self.assertEqual(
            [Car("a", 1).wheels(), Bike("a", 1).wheels(),
             Truck("a", 1, 1).wheels()], [4, 2, 6])

    def test_describe(self):
        """Опис базовий і розширений."""
        self.assertEqual(Car("Skoda", 180).describe(),
                         "Skoda, 180 км/год, коліс: 4")
        self.assertIn("вантаж: 10 т", Truck("MAN", 90, 10).describe())

    def test_super_init_called(self):
        """Конструктор предка виконується (марка збережена)."""
        t = Truck("MAN", 90, 10)
        self.assertEqual((t.brand, t.speed, t.capacity), ("MAN", 90, 10))

    def test_isinstance(self):
        """Усі нащадки — Vehicle."""
        self.assertIsInstance(Bike("a", 1), Vehicle)
        self.assertNotIsInstance(Bike("a", 1), Car)

    def test_invalid(self):
        """Некоректні дані."""
        with self.assertRaises(ValueError):
            Car("a", -1)
        with self.assertRaises(ValueError):
            Truck("a", 1, 0)


if __name__ == "__main__":
    unittest.main()
