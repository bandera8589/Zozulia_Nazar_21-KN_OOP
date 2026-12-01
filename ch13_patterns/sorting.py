"""Задача 13.6: патерн Strategy."""
import operator
from abc import ABC, abstractmethod


class SortStrategy(ABC):
    """Стратегія сортування."""

    @abstractmethod
    def sort(self, items, less=operator.lt):
        """Повертає новий відсортований список."""


class BubbleSort(SortStrategy):
    """Бульбашкове сортування."""

    def sort(self, items, less=operator.lt):
        """Бульбашкове сортування."""
        result = list(items)
        for end in range(len(result) - 1, 0, -1):
            for i in range(end):
                if less(result[i + 1], result[i]):
                    result[i], result[i + 1] = result[i + 1], result[i]
        return result


class InsertionSort(SortStrategy):
    """Сортування вставками."""

    def sort(self, items, less=operator.lt):
        """Сортування вставками."""
        result = list(items)
        for i in range(1, len(result)):
            j, value = i, result[i]
            while j > 0 and less(value, result[j - 1]):
                result[j] = result[j - 1]
                j -= 1
            result[j] = value
        return result


class MergeSort(SortStrategy):
    """Сортування злиттям."""

    def sort(self, items, less=operator.lt):
        """Сортування злиттям (рекурсивно)."""
        if len(items) <= 1:
            return list(items)
        mid = len(items) // 2
        left = self.sort(items[:mid], less)
        right = self.sort(items[mid:], less)
        merged = []
        while left and right:
            take = right if less(right[0], left[0]) else left
            merged.append(take.pop(0))
        return merged + left + right


class Sorter:
    """Контекст: використовує поточну стратегію."""

    def __init__(self, strategy):
        """Приймає стратегію."""
        self._strategy = strategy

    def set_strategy(self, strategy):
        """Змінює стратегію під час виконання."""
        self._strategy = strategy

    def sort(self, items):
        """Сортує за допомогою стратегії."""
        return self._strategy.sort(items)


def demo():
    """Показує зміну стратегії."""
    sorter = Sorter(BubbleSort())
    print(sorter.sort([3, 1, 2]))
    sorter.set_strategy(MergeSort())
    print(sorter.sort([5, 4, 3, 2, 1]))


if __name__ == "__main__":
    demo()
