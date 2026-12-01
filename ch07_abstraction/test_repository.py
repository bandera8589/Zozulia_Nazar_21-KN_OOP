"""Тести до задачі 7.6."""
import unittest

from ch07_abstraction.repository import (
    InMemoryRepository, Repository, Student)


class TestRepository(unittest.TestCase):
    """Тести репозиторію."""

    def setUp(self):
        """Готує репозиторій із двома студентами."""
        self.repo = InMemoryRepository()
        self.repo.add(Student(1, "Іван"))
        self.repo.add(Student(2, "Олена"))

    def test_abstract(self):
        """Repository() створити не можна."""
        with self.assertRaises(TypeError):
            Repository()

    def test_get_all_remove(self):
        """Читання, список, видалення."""
        self.assertEqual(self.repo.get(1).name, "Іван")
        self.assertEqual(len(self.repo.all()), 2)
        self.repo.remove(1)
        self.assertEqual([s.id for s in self.repo.all()], [2])

    def test_duplicate_id(self):
        """Дублікат id відхиляється."""
        with self.assertRaises(ValueError):
            self.repo.add(Student(1, "Інший"))

    def test_missing(self):
        """Відсутній id: KeyError для get і remove."""
        with self.assertRaises(KeyError):
            self.repo.get(99)
        with self.assertRaises(KeyError):
            self.repo.remove(99)


if __name__ == "__main__":
    unittest.main()
