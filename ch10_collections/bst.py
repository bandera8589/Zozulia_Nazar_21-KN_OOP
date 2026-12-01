"""Задача 10.7: бінарне дерево пошуку."""


class _Node:
    """Вузол дерева."""

    def __init__(self, value):
        """Створює вузол без нащадків."""
        self.value = value
        self.left = None
        self.right = None

    def height(self):
        """Висота піддерева (лист має висоту 1)."""
        left = self.left.height() if self.left else 0
        right = self.right.height() if self.right else 0
        return 1 + max(left, right)

    def in_order(self):
        """Обхід «ліве — вузол — праве» (генератор)."""
        if self.left:
            yield from self.left.in_order()
        yield self.value
        if self.right:
            yield from self.right.in_order()


class BST:
    """Бінарне дерево пошуку без дублікатів."""

    def __init__(self):
        """Створює порожнє дерево."""
        self._root = None
        self._size = 0

    def insert(self, value):
        """Додає значення; дублікат ігнорується."""
        if self._root is None:
            self._root = _Node(value)
            self._size = 1
            return
        node = self._root
        while value != node.value:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, _Node(value))
                self._size += 1
                return
            node = child

    def __contains__(self, value):
        """Чи є значення в дереві."""
        node = self._root
        while node is not None and node.value != value:
            node = node.left if value < node.value else node.right
        return node is not None

    def __len__(self):
        """Кількість елементів."""
        return self._size

    def __iter__(self):
        """Обхід від меншого до більшого."""
        if self._root:
            yield from self._root.in_order()

    def height(self):
        """Висота дерева (порожнє — 0)."""
        return self._root.height() if self._root else 0

    def min(self):
        """Найменше значення (ValueError, якщо порожнє)."""
        if not self._root:
            raise ValueError("Дерево порожнє")
        return next(iter(self))

    def max(self):
        """Найбільше значення (ValueError, якщо порожнє)."""
        if not self._root:
            raise ValueError("Дерево порожнє")
        node = self._root
        while node.right:
            node = node.right
        return node.value


def demo():
    """Показує дерево."""
    tree = BST()
    for x in (5, 3, 8, 1, 4, 9):
        tree.insert(x)
    print(list(tree), len(tree), tree.height())
    print(tree.min(), tree.max(), 4 in tree)


if __name__ == "__main__":
    demo()
