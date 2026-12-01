"""Тести до задачі 13.7 (Observer)."""
import unittest

from ch13_patterns.observer import (
    AlertObserver, Observer, PriceLogger, Stock)


class TestObserver(unittest.TestCase):
    """Тести Stock та його підписників."""

    def test_logger_and_alert(self):
        """Обидва підписники реагують на зміни."""
        stock = Stock("A", 100)
        logger, alert = PriceLogger(), AlertObserver(120)
        stock.attach(logger)
        stock.attach(alert)
        stock.price = 110
        stock.price = 130
        self.assertEqual(logger.history, [("A", 110), ("A", 130)])
        self.assertEqual(alert.alerts, ["A: 130 > 120"])

    def test_detach(self):
        """Після detach сповіщення не надходять; повторний — ValueError."""
        stock, logger = Stock("A", 1), PriceLogger()
        stock.attach(logger)
        stock.detach(logger)
        stock.price = 2
        self.assertEqual(logger.history, [])
        with self.assertRaises(ValueError):
            stock.detach(logger)

    def test_threshold_boundary(self):
        """Ціна, що дорівнює порогу, не викликає сповіщення."""
        stock, alert = Stock("A", 1), AlertObserver(10)
        stock.attach(alert)
        stock.price = 10
        self.assertEqual(alert.alerts, [])

    def test_extension_new_observer(self):
        """Новий спостерігач без змін Stock."""
        class Counter(Observer):
            """Рахує оновлення."""

            count = 0

            def update(self, symbol, price):
                """Збільшує лічильник."""
                self.count += 1
        stock, counter = Stock("A", 1), Counter()
        stock.attach(counter)
        stock.price = 2
        stock.price = 3
        self.assertEqual(counter.count, 2)

    def test_invalid_price(self):
        """Некоректна ціна відхиляється без сповіщень."""
        stock, logger = Stock("A", 1), PriceLogger()
        stock.attach(logger)
        with self.assertRaises(ValueError):
            stock.price = 0
        self.assertEqual(logger.history, [])


if __name__ == "__main__":
    unittest.main()
