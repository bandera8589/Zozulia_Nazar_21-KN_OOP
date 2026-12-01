"""Тести до задачі 10.6."""
import unittest

from ch10_collections.sorted_list import SortedList


class TestSortedList(unittest.TestCase):
    """Тести SortedList."""

    def test_always_sorted(self):
        """Порядок зберігається після add."""
        s = SortedList([5, 1, 3])
        for x in (4, 0, 9, 3):
            s.add(x)
        self.assertEqual(list(s), [0, 1, 3, 3, 4, 5, 9])

    def test_contains(self):
        """Пошук наявних, відсутніх і крайніх значень."""
        s = SortedList([1, 3, 5])
        self.assertTrue(1 in s and 5 in s and 3 in s)
        self.assertFalse(0 in s or 4 in s or 6 in s)
        self.assertFalse(1 in SortedList())

    def test_remove(self):
        """Видалення й ValueError для відсутнього елемента."""
        s = SortedList([1, 2, 3])
        s.remove(2)
        self.assertEqual(list(s), [1, 3])
        for missing in (2, 10, -1):
            with self.assertRaises(ValueError):
                s.remove(missing)

    def test_len_getitem_repr(self):
        """len, індексація, зріз, repr."""
        s = SortedList([3, 1, 2])
        self.assertEqual((len(s), s[0], s[-1], s[1:]), (3, 1, 3, [2, 3]))
        self.assertEqual(repr(s), "SortedList([1, 2, 3])")

    def test_strings(self):
        """Працює з будь-якими порівнянними типами."""
        self.assertEqual(list(SortedList(["b", "a"])), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
