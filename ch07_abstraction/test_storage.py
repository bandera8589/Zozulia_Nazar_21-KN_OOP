"""Тести до задачі 7.3."""
import unittest

from ch07_abstraction.storage import (
    CountingStorage, MemoryStorage, Storage, backup)


class TestStorage(unittest.TestCase):
    """Тести сховищ."""

    def test_abstract(self):
        """Storage() створити не можна."""
        with self.assertRaises(TypeError):
            Storage()

    def test_memory_storage(self):
        """Збереження, читання, видалення, ключі."""
        s = MemoryStorage()
        s.save("a", 1)
        self.assertEqual((s.load("a"), s.keys()), (1, ["a"]))
        s.delete("a")
        self.assertEqual(s.keys(), [])

    def test_load_missing(self):
        """Відсутній ключ дає KeyError."""
        with self.assertRaises(KeyError):
            MemoryStorage().load("zzz")

    def test_counting_wrapper(self):
        """Обгортка рахує операції й делегує."""
        c = CountingStorage(MemoryStorage())
        c.save("a", 1)
        c.load("a")
        c.keys()
        self.assertEqual(c.operations, 3)

    def test_backup(self):
        """Резервна копія в інший тип сховища; порожнє джерело."""
        src, dst = MemoryStorage(), CountingStorage(MemoryStorage())
        src.save("a", 1)
        src.save("b", 2)
        self.assertEqual(backup(src, dst), 2)
        self.assertEqual(dst.load("b"), 2)
        self.assertEqual(backup(MemoryStorage(), MemoryStorage()), 0)


if __name__ == "__main__":
    unittest.main()
