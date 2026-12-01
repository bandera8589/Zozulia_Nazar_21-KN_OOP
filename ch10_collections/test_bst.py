"""Тести до задачі 10.7."""
import unittest

from ch10_collections.bst import BST


def build(values):
    """Будує дерево зі значень."""
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


class TestBST(unittest.TestCase):
    """Тести BST."""

    def test_in_order_sorted(self):
        """Обхід дає відсортовану послідовність."""
        self.assertEqual(list(build([5, 3, 8, 1, 4, 9, 7])),
                         [1, 3, 4, 5, 7, 8, 9])

    def test_contains_and_len(self):
        """in, len; дублікати не додаються."""
        t = build([5, 3, 8, 3, 5])
        self.assertEqual(len(t), 3)
        self.assertTrue(8 in t and 3 in t)
        self.assertFalse(7 in t)

    def test_height(self):
        """Висота: порожнє, один вузол, збалансоване, «ланцюжок»."""
        self.assertEqual(BST().height(), 0)
        self.assertEqual(build([1]).height(), 1)
        self.assertEqual(build([2, 1, 3]).height(), 2)
        self.assertEqual(build(range(1, 6)).height(), 5)

    def test_min_max(self):
        """Мінімум і максимум; порожнє дерево — ValueError."""
        t = build([5, 3, 8, 1, 9])
        self.assertEqual((t.min(), t.max()), (1, 9))
        with self.assertRaises(ValueError):
            BST().min()
        with self.assertRaises(ValueError):
            BST().max()

    def test_empty(self):
        """Порожнє дерево."""
        t = BST()
        self.assertEqual((list(t), len(t), 1 in t), ([], 0, False))


if __name__ == "__main__":
    unittest.main()
