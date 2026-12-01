"""Задача 4.2: звичайний дріб."""
from functools import total_ordering
from math import gcd


def _coerce(value):
    """Перетворює ціле на Fraction; для інших типів — None."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int) and not isinstance(value, bool):
        return Fraction(value)
    return None


def _binary(method):
    """Декоратор: повертає NotImplemented для несумісного операнда."""
    def wrapper(self, other):
        other = _coerce(other)
        return NotImplemented if other is None else method(self, other)
    return wrapper


@total_ordering
class Fraction:
    """Дріб із автоматичним скороченням."""

    def __init__(self, numerator, denominator=1):
        """Створює дріб; знаменник не може бути нулем."""
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        divisor = gcd(numerator, denominator) * (-1 if denominator < 0 else 1)
        self.numerator = numerator // divisor
        self.denominator = denominator // divisor

    @_binary
    def __add__(self, other):
        """Сума."""
        top = self.numerator * other.denominator
        top += other.numerator * self.denominator
        return Fraction(top, self.denominator * other.denominator)

    @_binary
    def __sub__(self, other):
        """Різниця."""
        return self + Fraction(-other.numerator, other.denominator)

    @_binary
    def __mul__(self, other):
        """Добуток."""
        return Fraction(self.numerator * other.numerator,
                        self.denominator * other.denominator)

    @_binary
    def __truediv__(self, other):
        """Частка."""
        return Fraction(self.numerator * other.denominator,
                        self.denominator * other.numerator)

    __radd__ = __add__
    __rmul__ = __mul__

    @_binary
    def __eq__(self, other):
        """Рівність (дроби вже скорочені)."""
        return (self.numerator, self.denominator) == (
            other.numerator, other.denominator)

    @_binary
    def __lt__(self, other):
        """Менше (решта порівнянь — через total_ordering)."""
        return (self.numerator * other.denominator
                < other.numerator * self.denominator)

    def __hash__(self):
        """Хеш за чисельником і знаменником."""
        return hash((self.numerator, self.denominator))

    def __float__(self):
        """Перетворення на float."""
        return self.numerator / self.denominator

    def __repr__(self):
        """Технічне подання."""
        return f"Fraction({self.numerator}, {self.denominator})"

    def __str__(self):
        """Зручне подання: «1/2» або «3»."""
        if self.denominator == 1:
            return str(self.numerator)
        return f"{self.numerator}/{self.denominator}"


def demo():
    """Показує операції."""
    a, b = Fraction(1, 2), Fraction(2, 6)
    print(a, b, a + b, a - b, a * b, a / b, a > b, float(a), 1 + a)


if __name__ == "__main__":
    demo()
