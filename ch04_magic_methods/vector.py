"""Задача 4.1: двовимірний вектор."""
import math


def _is_number(value):
    """Перевіряє, що значення — число (не bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Vector:
    """Двовимірний вектор (x, y)."""

    def __init__(self, x, y):
        """Створює вектор із двох чисел."""
        if not (_is_number(x) and _is_number(y)):
            raise ValueError("Координати мають бути числами")
        self.x = x
        self.y = y

    def dot(self, other):
        """Скалярний добуток."""
        return self.x * other.x + self.y * other.y

    def __add__(self, other):
        """Сума векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Різниця векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        """Множення на число: v * k."""
        if not _is_number(k):
            return NotImplemented
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__

    def __neg__(self):
        """Протилежний вектор."""
        return Vector(-self.x, -self.y)

    def __abs__(self):
        """Довжина вектора."""
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        """Рівність координат."""
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        """Хеш за координатами."""
        return hash((self.x, self.y))

    def __repr__(self):
        """Технічне подання."""
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        """Зручне подання."""
        return f"({self.x}, {self.y})"


def demo():
    """Показує оператори."""
    a, b = Vector(1, 2), Vector(3, 4)
    print(a + b, a - b, 2 * a, a * 2, -a, abs(b), a.dot(b), a == b)


if __name__ == "__main__":
    demo()
