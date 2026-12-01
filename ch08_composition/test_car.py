"""Тести до задачі 8.1."""
import unittest

from ch08_composition.car import Car


class TestCar(unittest.TestCase):
    """Тести автомобіля."""

    def test_drive_with_engine(self):
        """Поїздка збільшує пробіг."""
        c = Car("A", 100)
        c.start()
        c.drive(10)
        c.drive(5)
        self.assertEqual(c.mileage, 15)

    def test_drive_without_engine(self):
        """Без запуску двигуна — RuntimeError; після stop теж."""
        c = Car("A", 100)
        with self.assertRaises(RuntimeError):
            c.drive(1)
        c.start()
        c.stop()
        with self.assertRaises(RuntimeError):
            c.drive(1)

    def test_delegation(self):
        """start/stop делегуються двигуну."""
        c = Car("A", 100)
        c.start()
        self.assertTrue(c.is_running)
        c.stop()
        self.assertFalse(c.is_running)

    def test_each_car_has_own_engine(self):
        """У кожного автомобіля власний двигун."""
        a, b = Car("A", 100), Car("B", 100)
        a.start()
        self.assertFalse(b.is_running)

    def test_invalid(self):
        """Некоректні дані; пробіг лише для читання."""
        c = Car("A", 100)
        c.start()
        with self.assertRaises(ValueError):
            c.drive(-1)
        with self.assertRaises(ValueError):
            Car("A", 0)
        with self.assertRaises(AttributeError):
            c.mileage = 5


if __name__ == "__main__":
    unittest.main()
