"""Задача 1.7: стек цілих чисел."""


class Stack:
    """Стек цілих чисел."""

    def __init__(self):
        """Створює порожній стек."""
        self._items = []

    def push(self, x):
        """Кладе ціле число на вершину."""
        if not isinstance(x, int):
            raise TypeError("Стек приймає лише цілі числа")
        self._items.append(x)

    def pop(self):
        """Знімає вершину; None, якщо стек порожній."""
        return self._items.pop() if self._items else None

    def peek(self):
        """Повертає вершину, не знімаючи; None, якщо порожній."""
        return self._items[-1] if self._items else None

    def size(self):
        """Повертає кількість елементів."""
        return len(self._items)

    def is_empty(self):
        """Повертає True, якщо стек порожній."""
        return not self._items


def demo():
    """Показує незалежність двох стеків."""
    a, b = Stack(), Stack()
    a.push(1)
    a.push(2)
    print(a.pop(), a.peek(), a.size(), "|", b.pop(), b.is_empty())


if __name__ == "__main__":
    demo()
