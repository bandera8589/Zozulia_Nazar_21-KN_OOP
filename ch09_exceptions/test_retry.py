"""Тести до задачі 9.4."""
import unittest

from ch09_exceptions.retry import Flaky, RetryError, retry


class TestRetry(unittest.TestCase):
    """Тести retry()."""

    def test_success_after_failures(self):
        """Успіх на третій спробі."""
        f = Flaky(2)
        self.assertEqual(retry(f, 3, ConnectionError), "ok")
        self.assertEqual(f.calls, 3)

    def test_stops_at_first_success(self):
        """Після успіху функція більше не викликається."""
        f = Flaky(0)
        retry(f, 5, ConnectionError)
        self.assertEqual(f.calls, 1)

    def test_retry_error_collects_all(self):
        """Після вичерпання спроб — RetryError зі списком помилок."""
        with self.assertRaises(RetryError) as ctx:
            retry(Flaky(5), 3, ConnectionError)
        self.assertEqual(len(ctx.exception.errors), 3)
        self.assertIsInstance(ctx.exception.errors[0], ConnectionError)

    def test_other_exceptions_propagate(self):
        """Помилки не зі списку не повторюються."""
        calls = []

        def broken():
            """Завжди кидає ValueError."""
            calls.append(1)
            raise ValueError("x")
        with self.assertRaises(ValueError):
            retry(broken, 3, ConnectionError)
        self.assertEqual(len(calls), 1)

    def test_invalid_attempts(self):
        """Нуль спроб відхиляється."""
        with self.assertRaises(ValueError):
            retry(Flaky(0), 0, ConnectionError)


if __name__ == "__main__":
    unittest.main()
