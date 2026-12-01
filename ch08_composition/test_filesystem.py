"""Тести до задачі 8.9."""
import unittest

from ch08_composition.filesystem import File, Folder


class TestFilesystem(unittest.TestCase):
    """Тести файлової системи."""

    def setUp(self):
        """Будує дерево root → (a.txt, docs → (b.pdf, deep → c.md))."""
        self.root, docs, deep = Folder("root"), Folder("docs"), Folder("deep")
        self.root.add(File("a.txt", 10))
        self.root.add(docs)
        docs.add(File("b.pdf", 200))
        docs.add(deep)
        deep.add(File("c.md", 5))

    def test_total_size_and_count(self):
        """Розмір і кількість файлів по всьому дереву."""
        self.assertEqual(self.root.total_size(), 215)
        self.assertEqual(self.root.count_files(), 3)

    def test_find(self):
        """Пошук на різних рівнях і відсутній файл."""
        self.assertEqual(self.root.find("a.txt"), "root/a.txt")
        self.assertEqual(self.root.find("c.md"), "root/docs/deep/c.md")
        self.assertIsNone(self.root.find("zzz"))

    def test_empty_folder(self):
        """Порожня тека."""
        empty = Folder("e")
        self.assertEqual((empty.total_size(), empty.count_files()), (0, 0))

    def test_invalid(self):
        """Некоректні дані."""
        with self.assertRaises(TypeError):
            self.root.add("файл")
        with self.assertRaises(ValueError):
            File("x", -1)


if __name__ == "__main__":
    unittest.main()
