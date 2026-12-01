"""Задача 7.8: Countdown на основі collections.abc.Sequence."""
from collections.abc import Sequence


class Countdown(Sequence):
    """Послідовність n, n-1, ..., 1; реалізовано лише len і getitem."""

    def __init__(self, n):
        """Створює зворотний відлік від n."""
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self._n = n

    def __len__(self):
        """Кількість елементів."""
        return self._n

    def __getitem__(self, index):
        """Елемент за індексом; зрізи повертають список."""
        if isinstance(index, slice):
            return [self[i] for i in range(*index.indices(self._n))]
        if not -self._n <= index < self._n:
            raise IndexError("Індекс поза межами")
        return self._n - (index % self._n)


def demo():
    """Показує методи, отримані «безкоштовно»."""
    c = Countdown(5)
    print(list(c), 3 in c, c.index(2), c.count(4), list(reversed(c)), c[1:3])


if __name__ == "__main__":
    demo()
