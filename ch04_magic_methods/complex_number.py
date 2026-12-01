"""Задача 4.5: комплексне число."""
import math


def _is_real(value):
    """Перевіряє, що значення — дійсне число."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _coerce(value):
    """Перетворює дійсне число на Complex; інше — None."""
    if isinstance(value, Complex):
        return value
    return Complex(value) if _is_real(value) else None


def _binary(method):
    """Декоратор: NotImplemented для несумісного операнда."""
    def wrapper(self, other):
        other = _coerce(other)
        return NotImplemented if other is None else method(self, other)
    return wrapper


class Complex:
    """Комплексне число re + im·i."""

    def __init__(self, re=0, im=0):
        """Створює число з двох дійсних."""
        if not (_is_real(re) and _is_real(im)):
            raise ValueError("Частини мають бути дійсними числами")
        self.re = re
        self.im = im

    def conjugate(self):
        """Спряжене число."""
        return Complex(self.re, -self.im)

    @_binary
    def __add__(self, other):
        """Сума."""
        return Complex(self.re + other.re, self.im + other.im)

    @_binary
    def __sub__(self, other):
        """Різниця."""
        return Complex(self.re - other.re, self.im - other.im)

    @_binary
    def __mul__(self, other):
        """Добуток."""
        return Complex(self.re * other.re - self.im * other.im,
                       self.re * other.im + self.im * other.re)

    __radd__ = __add__
    __rmul__ = __mul__

    @_binary
    def __rsub__(self, other):
        """Різниця «число − комплексне»."""
        return other - self

    def __abs__(self):
        """Модуль."""
        return math.hypot(self.re, self.im)

    @_binary
    def __eq__(self, other):
        """Рівність (з дійсними числами теж)."""
        return (self.re, self.im) == (other.re, other.im)

    def __hash__(self):
        """Хеш за частинами."""
        return hash((self.re, self.im))

    def __repr__(self):
        """Технічне подання."""
        return f"Complex({self.re}, {self.im})"

    def __str__(self):
        """Вигляд «a+bi»."""
        sign = "-" if self.im < 0 else "+"
        return f"{self.re}{sign}{abs(self.im)}i"


def demo():
    """Показує операції."""
    c = Complex(3, 4)
    print(c, c + 2, 2 + c, 2 - c, c * c, abs(c), c.conjugate(), c == c)


if __name__ == "__main__":
    demo()
