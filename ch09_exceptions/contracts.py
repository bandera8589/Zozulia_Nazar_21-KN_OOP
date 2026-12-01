"""Задача 9.7: контракти через декоратори."""
from functools import wraps


class ContractError(Exception):
    """Порушено контракт функції."""


def requires(pred, msg):
    """Передумова: pred(*args, **kwargs) має бути істинною."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError(f"Передумова: {msg}")
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def ensures(pred, msg):
    """Післяумова: pred(result, *args, **kwargs) має бути істинною."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError(f"Післяумова: {msg}")
            return result
        return wrapper
    return decorator


@requires(lambda n: n >= 0, "n ≥ 0")
@ensures(lambda r, n: r * r <= n < (r + 1) ** 2, "r² ≤ n < (r+1)²")
def isqrt(n):
    """Цілий квадратний корінь (бінарний пошук)."""
    low, high = 0, n + 1
    while high - low > 1:
        mid = (low + high) // 2
        low, high = (mid, high) if mid * mid <= n else (low, mid)
    return low


class Stack:
    """Стек із контрактом на pop()."""

    def __init__(self):
        """Створює порожній стек."""
        self._items = []

    def push(self, item):
        """Кладе елемент."""
        self._items.append(item)

    def is_empty(self):
        """Чи порожній стек."""
        return not self._items

    @requires(lambda self: not self.is_empty(), "стек не порожній")
    def pop(self):
        """Знімає вершину."""
        return self._items.pop()


def demo():
    """Показує успіх і порушення контрактів."""
    print(isqrt(17), isqrt(0))
    try:
        isqrt(-1)
    except ContractError as error:
        print(error)
    try:
        Stack().pop()
    except ContractError as error:
        print(error)


if __name__ == "__main__":
    demo()
