"""Тести до задачі 7.10."""
import unittest

from ch07_abstraction.files import (
    MemoryFile, ReadOnlyFile, Readable, Writable, copy)


class TestFiles(unittest.TestCase):
    """Тести інтерфейсів файлів."""

    def test_abstract(self):
        """Інтерфейси створити не можна."""
        for interface in (Readable, Writable):
            with self.assertRaises(TypeError):
                interface()

    def test_copy(self):
        """Копіювання між різними реалізаціями."""
        dst = MemoryFile("a")
        copy(ReadOnlyFile("bc"), dst)
        self.assertEqual(dst.read(), "abc")

    def test_copy_empty(self):
        """Граничний випадок: порожнє джерело."""
        dst = MemoryFile()
        copy(MemoryFile(), dst)
        self.assertEqual(dst.read(), "")

    def test_copy_type_checks(self):
        """Ціль без Writable і джерело без Readable — TypeError."""
        with self.assertRaises(TypeError):
            copy(MemoryFile("x"), ReadOnlyFile("y"))
        with self.assertRaises(TypeError):
            copy("текст", MemoryFile())

    def test_interfaces(self):
        """MemoryFile реалізує обидва інтерфейси, ReadOnlyFile — один."""
        self.assertIsInstance(MemoryFile(), Writable)
        self.assertNotIsInstance(ReadOnlyFile(""), Writable)


if __name__ == "__main__":
    unittest.main()
