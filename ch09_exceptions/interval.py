"""Задача 9.8: інваріант класу Interval (lo <= hi)."""


class InvariantError(Exception):
    """Порушено інваріант класу."""


class Interval:
    """Інтервал [lo, hi]; змінюється лише атомарно."""

    def __init__(self, lo, hi):
        """Створює інтервал; перевіряє інваріант."""
        self._check(lo, hi)
        self.lo = lo
        self.hi = hi

    @staticmethod
    def _check(lo, hi):
        """Кидає InvariantError, якщо lo > hi."""
        if lo > hi:
            raise InvariantError(f"Порушено lo <= hi: {lo} > {hi}")

    def _assign(self, lo, hi):
        """Спершу перевіряє, потім змінює (об'єкт не псується)."""
        self._check(lo, hi)
        self.lo = lo
        self.hi = hi

    def shift(self, d):
        """Зсуває інтервал на d."""
        self._assign(self.lo + d, self.hi + d)

    def widen(self, k):
        """Розширює інтервал на k з кожного боку (k < 0 звужує)."""
        self._assign(self.lo - k, self.hi + k)

    def set_lo(self, x):
        """Задає нову нижню межу."""
        self._assign(x, self.hi)

    def __repr__(self):
        """Технічне подання."""
        return f"Interval({self.lo}, {self.hi})"


def demo():
    """Показує, що об'єкт не змінюється при помилці."""
    i = Interval(1, 5)
    i.widen(2)
    try:
        i.set_lo(100)
    except InvariantError as error:
        print(error, i)


if __name__ == "__main__":
    demo()
