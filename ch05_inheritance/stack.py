"""Задача 5.9: стек і його нащадки."""


class StackFullError(Exception):
    """Стек переповнений."""


class Stack:
    """Простий стек."""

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

    def size(self):
        """Кількість елементів."""
        return len(self._items)


class LimitedStack(Stack):
    """Стек з обмеженням розміру."""

    def __init__(self, max_size):
        """Створює стек не більше max_size елементів."""
        super().__init__()
        if max_size <= 0:
            raise ValueError("Розмір має бути додатним")
        self.max_size = max_size

    def push(self, item):
        """Кладе елемент або кидає StackFullError."""
        if self.size() >= self.max_size:
            raise StackFullError(f"Стек заповнений ({self.max_size})")
        super().push(item)


class CountingStack(Stack):
    """Стек, що рахує виклики push."""

    def __init__(self):
        """Створює стек із нульовим лічильником."""
        super().__init__()
        self.push_count = 0

    def push(self, item):
        """Збільшує лічильник і кладе елемент."""
        self.push_count += 1
        super().push(item)


def demo():
    """Показує обидва нащадки."""
    limited, counting = LimitedStack(2), CountingStack()
    limited.push(1)
    limited.push(2)
    try:
        limited.push(3)
    except StackFullError as error:
        print("Помилка:", error)
    counting.push("a")
    counting.push("b")
    counting.pop()
    print(counting.push_count, counting.size())


if __name__ == "__main__":
    demo()
