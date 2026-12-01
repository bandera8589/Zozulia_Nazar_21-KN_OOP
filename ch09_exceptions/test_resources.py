"""Тести до задачі 9.6."""
import unittest

from ch09_exceptions.resources import Resource, opened


class TestResources(unittest.TestCase):
    """Тести менеджерів ресурсів."""

    def test_nested_order_class(self):
        """Вкладені ресурси закриваються у зворотному порядку."""
        log = []
        with Resource("a", log):
            with Resource("b", log):
                log.append("work")
        self.assertEqual(
            log, ["open a", "open b", "work", "close b", "close a"])

    def test_nested_order_generator(self):
        """Те саме для @contextmanager."""
        log = []
        with opened("a", log), opened("b", log):
            pass
        self.assertEqual(log, ["open a", "open b", "close b", "close a"])

    def test_closed_on_error(self):
        """Ресурси закриваються при помилці, виняток не гаситься."""
        log = []
        with self.assertRaises(RuntimeError):
            with Resource("a", log), opened("b", log):
                raise RuntimeError("збій")
        self.assertEqual(log, ["open a", "open b", "close b", "close a"])

    def test_enter_returns_value(self):
        """__enter__ повертає ресурс, opened — ім'я."""
        log = []
        with Resource("a", log) as res, opened("b", log) as name:
            self.assertEqual((res.name, name), ("a", "b"))


if __name__ == "__main__":
    unittest.main()
