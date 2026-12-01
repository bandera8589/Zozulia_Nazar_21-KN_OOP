"""Задача 4.6: многочлен."""
from itertools import zip_longest


def _term(coef, power):
    """Текст одного доданка без знака: «2x^2», «x», «3»."""
    number = f"{abs(coef):g}"
    if power == 0:
        return number
    prefix = "" if abs(coef) == 1 else number
    return prefix + "x" + ("" if power == 1 else f"^{power}")


class Polynomial:
    """Многочлен; коефіцієнти задаються від a₀."""

    def __init__(self, coefficients):
        """Створює многочлен, відкидаючи старші нулі."""
        coeffs = list(coefficients)
        if not coeffs:
            raise ValueError("Потрібен хоча б один коефіцієнт")
        while len(coeffs) > 1 and coeffs[-1] == 0:
            coeffs.pop()
        self._coeffs = tuple(coeffs)

    @property
    def degree(self):
        """Степінь (для нульового многочлена — 0)."""
        return len(self._coeffs) - 1

    def __add__(self, other):
        """Сума многочленів."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        pairs = zip_longest(self._coeffs, other._coeffs, fillvalue=0)
        return Polynomial([a + b for a, b in pairs])

    def __mul__(self, other):
        """Добуток многочленів."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        result = [0] * (self.degree + other.degree + 1)
        for i, a in enumerate(self._coeffs):
            for j, b in enumerate(other._coeffs):
                result[i + j] += a * b
        return Polynomial(result)

    def __call__(self, x):
        """Значення в точці x (схема Горнера)."""
        result = 0
        for coef in reversed(self._coeffs):
            result = result * x + coef
        return result

    def __eq__(self, other):
        """Рівність за коефіцієнтами."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self._coeffs == other._coeffs

    def __hash__(self):
        """Хеш за коефіцієнтами."""
        return hash(self._coeffs)

    def __repr__(self):
        """Технічне подання."""
        return f"Polynomial({list(self._coeffs)})"

    def __str__(self):
        """Вигляд «1 + 2x^2»."""
        parts = [(c, i) for i, c in enumerate(self._coeffs) if c != 0]
        if not parts:
            return "0"
        first, power = parts[0]
        text = ("-" if first < 0 else "") + _term(first, power)
        for coef, power in parts[1:]:
            sign = " - " if coef < 0 else " + "
            text += sign + _term(coef, power)
        return text


def demo():
    """Показує операції."""
    p, q = Polynomial([1, 0, 2]), Polynomial([0, 1])
    print(p, "|", q, "|", p + q, "|", p * q, "|", p(3), p.degree)


if __name__ == "__main__":
    demo()
