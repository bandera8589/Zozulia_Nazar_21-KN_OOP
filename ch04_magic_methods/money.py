"""Задача 4.9: гроші (копійки + валюта)."""
from functools import total_ordering


@total_ordering
class Money:
    """Сума в копійках певної валюти."""

    def __init__(self, kopecks, currency="UAH"):
        """Створює суму з цілого числа копійок."""
        if not isinstance(kopecks, int) or isinstance(kopecks, bool):
            raise ValueError("Копійки мають бути цілим числом")
        self.kopecks = kopecks
        self.currency = currency

    def _check(self, other):
        """Операції дозволені лише в одній валюті."""
        if self.currency != other.currency:
            raise ValueError("Різні валюти")

    def __add__(self, other):
        """Сума двох сум однієї валюти."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self.kopecks + other.kopecks, self.currency)

    def __radd__(self, other):
        """Підтримка sum(): початкове значення 0."""
        if other == 0:
            return Money(self.kopecks, self.currency)
        return NotImplemented

    def __sub__(self, other):
        """Різниця двох сум однієї валюти."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self.kopecks - other.kopecks, self.currency)

    def __mul__(self, factor):
        """Множення на число (округлення до копійки)."""
        if not isinstance(factor, (int, float)):
            return NotImplemented
        return Money(round(self.kopecks * factor), self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        """Рівність суми й валюти."""
        if not isinstance(other, Money):
            return NotImplemented
        return (self.kopecks, self.currency) == (other.kopecks,
                                                 other.currency)

    def __lt__(self, other):
        """Менше (лише в одній валюті)."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return self.kopecks < other.kopecks

    def __bool__(self):
        """Істинна, якщо сума ненульова."""
        return self.kopecks != 0

    def __hash__(self):
        """Хеш за сумою й валютою."""
        return hash((self.kopecks, self.currency))

    def __repr__(self):
        """Технічне подання."""
        return f"Money({self.kopecks}, {self.currency!r})"

    def __str__(self):
        """Вигляд «12.50 UAH»."""
        sign = "-" if self.kopecks < 0 else ""
        whole, part = divmod(abs(self.kopecks), 100)
        return f"{sign}{whole}.{part:02d} {self.currency}"


def demo():
    """Показує операції."""
    a, b = Money(1250), Money(500)
    print(a + b, a - b, a * 2, 2 * a, a > b, bool(Money(0)),
          sum([a, b, Money(100)]))


if __name__ == "__main__":
    demo()
