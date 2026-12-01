"""Розширення задачі 13.6: підрахунок порівнянь без змін
існуючих стратегій."""
import operator

from ch13_patterns.sorting import SortStrategy


class CountingStrategy(SortStrategy):
    """Обгортка-стратегія, що лічить порівняння внутрішньої стратегії."""

    def __init__(self, inner):
        """Обгортає іншу стратегію."""
        self._inner = inner
        self.comparisons = 0

    def sort(self, items, less=operator.lt):
        """Сортує внутрішньою стратегією, рахуючи виклики less."""
        def counting_less(a, b):
            """Лічильник порівнянь."""
            self.comparisons += 1
            return less(a, b)
        return self._inner.sort(items, counting_less)
