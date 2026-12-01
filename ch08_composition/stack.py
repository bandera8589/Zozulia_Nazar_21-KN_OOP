"""Задача 8.6: стек через композицію (замість успадкування від list)."""


class Stack:
    """Стек. Список усередині — приватна деталь реалізації, тому
    зовні недоступні append, insert, sort тощо."""

    def __init__(self):
        """Створює порожній стек."""
        self._items = []

    def push(self, item):
        """Кладе елемент на вершину."""
        self._items.append(item)

    def pop(self):
        """Знімає вершину; IndexError, якщо стек порожній."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items.pop()

    def peek(self):
        """Повертає вершину; IndexError, якщо стек порожній."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items[-1]

    def size(self):
        """Кількість елементів."""
        return len(self._items)


def demo():
    """Показує, що «зайвих» методів list у стека немає."""
    s = Stack()
    s.push(1)
    s.push(2)
    print(s.peek(), s.pop(), s.size(), hasattr(s, "append"))


if __name__ == "__main__":
    demo()
