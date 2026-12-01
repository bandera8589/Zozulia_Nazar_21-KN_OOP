"""Тести до задачі 13.6 (Strategy)."""
import unittest

from ch13_patterns.sorting import (
    BubbleSort, InsertionSort, MergeSort, Sorter)
from ch13_patterns.sorting_counting import CountingStrategy

STRATEGIES = (BubbleSort, InsertionSort, MergeSort)


class TestSorting(unittest.TestCase):
    """Тести стратегій сортування."""

    def test_all_strategies_sort(self):
        """Усі стратегії сортують однаково, зокрема дублікати."""
        data = [5, 2, 9, 2, 1, 7]
        for strategy in STRATEGIES:
            self.assertEqual(Sorter(strategy()).sort(data),
                             [1, 2, 2, 5, 7, 9], strategy.__name__)

    def test_edge_cases(self):
        """Порожній, одноелементний і вже відсортований списки."""
        for strategy in STRATEGIES:
            s = Sorter(strategy())
            self.assertEqual(s.sort([]), [])
            self.assertEqual(s.sort([1]), [1])
            self.assertEqual(s.sort([1, 2, 3]), [1, 2, 3])

    def test_input_not_modified(self):
        """Вхідний список не змінюється."""
        data = [3, 1, 2]
        Sorter(BubbleSort()).sort(data)
        self.assertEqual(data, [3, 1, 2])

    def test_change_strategy_at_runtime(self):
        """Стратегію можна замінити під час виконання."""
        s = Sorter(BubbleSort())
        s.set_strategy(MergeSort())
        self.assertEqual(s.sort([2, 1]), [1, 2])

    def test_counting_strategy_extension(self):
        """Підрахунок порівнянь: відсортований список — менше порівнянь."""
        counting = CountingStrategy(InsertionSort())
        Sorter(counting).sort([1, 2, 3, 4])
        ordered = counting.comparisons
        counting.comparisons = 0
        Sorter(counting).sort([4, 3, 2, 1])
        self.assertEqual(ordered, 3)
        self.assertEqual(counting.comparisons, 6)


if __name__ == "__main__":
    unittest.main()
