"""Тести до задачі 9.10."""
import unittest

from ch09_exceptions.layers import (
    BatchError, NotFoundError, Repository, UserNotFoundError, UserService,
    process_all)


class TestLayers(unittest.TestCase):
    """Тести шарів і пакетної обробки."""

    def setUp(self):
        """Готує сервіс із двома користувачами."""
        self.service = UserService(Repository({1: "Іван", 2: "Олена"}))

    def test_repository_error(self):
        """Репозиторій кидає NotFoundError з id."""
        with self.assertRaises(NotFoundError) as ctx:
            Repository({}).get(5)
        self.assertEqual(ctx.exception.id, 5)

    def test_service_translates_error_with_cause(self):
        """Сервіс перетворює помилку й зберігає причину."""
        with self.assertRaises(UserNotFoundError) as ctx:
            self.service.get_user(9)
        self.assertEqual(ctx.exception.user_id, 9)
        self.assertIsInstance(ctx.exception.__cause__, NotFoundError)

    def test_process_all_success(self):
        """Без помилок повертає всі результати; порожній вхід — []."""
        self.assertEqual(process_all([1, 2], self.service.get_user),
                         ["Іван", "Олена"])
        self.assertEqual(process_all([], str), [])

    def test_process_all_collects_errors(self):
        """Обробка триває після помилок; BatchError зі всіма помилками."""
        seen = []

        def fn(x):
            """Запам'ятовує елемент і падає на непарних."""
            seen.append(x)
            if x % 2:
                raise ValueError(x)
            return x
        with self.assertRaises(BatchError) as ctx:
            process_all([1, 2, 3, 4], fn)
        self.assertEqual(seen, [1, 2, 3, 4])
        self.assertEqual([i for i, _ in ctx.exception.errors], [1, 3])


if __name__ == "__main__":
    unittest.main()
