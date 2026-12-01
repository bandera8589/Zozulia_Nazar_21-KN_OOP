"""Тести до задачі 7.7."""
import io
import unittest

from ch07_abstraction.loggers import (
    ListLogger, Logger, NullLogger, OrderService, StreamLogger)


class TestLoggers(unittest.TestCase):
    """Тести логерів і сервісу."""

    def test_abstract(self):
        """Logger() створити не можна."""
        with self.assertRaises(TypeError):
            Logger()

    def test_success_logged(self):
        """Успішне замовлення логується рівнем INFO."""
        log = ListLogger()
        OrderService(log).place(1, 100)
        self.assertEqual(log.records, [("INFO", "Замовлення 1 на 100 ок")])

    def test_error_logged(self):
        """Помилкове замовлення логується рівнем ERROR."""
        log = ListLogger()
        with self.assertRaises(ValueError):
            OrderService(log).place(2, 0)
        self.assertEqual(log.records[0][0], "ERROR")

    def test_stream_logger(self):
        """StreamLogger пише в переданий потік."""
        stream = io.StringIO()
        StreamLogger(stream).log("INFO", "привіт")
        self.assertEqual(stream.getvalue(), "[INFO] привіт\n")

    def test_null_logger(self):
        """NullLogger нічого не ламає."""
        OrderService(NullLogger()).place(1, 10)


if __name__ == "__main__":
    unittest.main()
