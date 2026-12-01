"""Задача 4.4: матриця."""


def _is_number(value):
    """Перевіряє, що значення — число."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Matrix:
    """Прямокутна матриця чисел."""

    def __init__(self, rows):
        """Створює матрицю зі списку рядків."""
        data = [list(row) for row in rows]
        if not data or not data[0]:
            raise ValueError("Матриця не може бути порожньою")
        if any(len(row) != len(data[0]) for row in data):
            raise ValueError("Усі рядки мають бути однакової довжини")
        self._rows = data

    @property
    def shape(self):
        """Розмір матриці (рядків, стовпців)."""
        return len(self._rows), len(self._rows[0])

    def __getitem__(self, key):
        """Елемент m[i, j]."""
        i, j = key
        return self._rows[i][j]

    def __add__(self, other):
        """Сума матриць однакового розміру."""
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Розміри матриць не збігаються")
        pairs = zip(self._rows, other._rows)
        return Matrix([[a + b for a, b in zip(r, s)] for r, s in pairs])

    def __mul__(self, other):
        """Множення на число або на матрицю."""
        if _is_number(other):
            return Matrix([[a * other for a in row] for row in self._rows])
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape[1] != other.shape[0]:
            raise ValueError("Розміри матриць не узгоджені")
        cols = list(zip(*other._rows))
        return Matrix([[sum(a * b for a, b in zip(r, c)) for c in cols]
                       for r in self._rows])

    def __rmul__(self, other):
        """Множення числа на матрицю: k * m."""
        if not _is_number(other):
            return NotImplemented
        return self * other

    def __eq__(self, other):
        """Рівність матриць."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._rows == other._rows

    def __repr__(self):
        """Технічне подання."""
        return f"Matrix({self._rows!r})"

    def __str__(self):
        """Рядки через пробіл, кожен — з нового рядка."""
        return "\n".join(" ".join(map(str, row)) for row in self._rows)


def demo():
    """Показує операції."""
    a, b = Matrix([[1, 2], [3, 4]]), Matrix([[0, 1], [1, 0]])
    print(a + b, a * b, 2 * a, a[1, 0], a == b, sep="\n")


if __name__ == "__main__":
    demo()
