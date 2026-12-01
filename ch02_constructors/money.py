"""Задача 2.7: гроші в копійках."""
from decimal import Decimal, InvalidOperation


class Money:
    """Сума в копійках (ціле невід'ємне число)."""

    def __init__(self, kopecks):
        """Створює суму з копійок."""
        if not isinstance(kopecks, int) or kopecks < 0:
            raise ValueError("Копійки — невід'ємне ціле число")
        self.kopecks = kopecks

    @classmethod
    def from_float(cls, x):
        """Створює суму з дробового числа гривень."""
        return cls(round(Decimal(str(x)) * 100))

    @classmethod
    def from_string(cls, text):
        """Створює суму з рядка на кшталт «12.50»."""
        try:
            return cls(round(Decimal(text) * 100))
        except InvalidOperation:
            raise ValueError(f"Некоректна сума: {text!r}") from None

    def to_float(self):
        """Повертає суму в гривнях."""
        return self.kopecks / 100

    def __str__(self):
        """Формат «12.50 грн»."""
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"


def demo():
    """Створює суми трьома способами."""
    print(Money(1250), Money.from_float(3.5), Money.from_string("0.05"))


if __name__ == "__main__":
    demo()
