"""Задача 10.4: ітератор і повторно ітерований клас."""


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі (вичерпується)."""

    def __init__(self, n):
        """Створює ітератор на n чисел."""
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self._left = n
        self._a, self._b = 0, 1

    def __iter__(self):
        """Ітератор повертає сам себе."""
        return self

    def __next__(self):
        """Наступне число або StopIteration."""
        if self._left == 0:
            raise StopIteration
        self._left -= 1
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        return value


class Countdown:
    """Ітерований об'єкт: кожен обхід починається спочатку."""

    def __init__(self, n):
        """Створює відлік від n до 1."""
        self._n = n

    def __iter__(self):
        """Щоразу створює новий обхід."""
        current = self._n
        while current > 0:
            yield current
            current -= 1


def demo():
    """Показує вичерпність і повторюваність."""
    fib, cd = Fibonacci(6), Countdown(3)
    print(list(fib), list(fib), "|", list(cd), list(cd))


if __name__ == "__main__":
    demo()
