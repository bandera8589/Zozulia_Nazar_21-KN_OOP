"""Задача 9.9: тип Result (успіх або помилка без винятків)."""


class Result:
    """Результат: або значення (ok), або помилка (err)."""

    def __init__(self, value=None, error=None):
        """Службовий конструктор; користуйтесь ok() і err()."""
        self._value = value
        self._error = error

    @classmethod
    def ok(cls, value):
        """Успішний результат."""
        return cls(value=value)

    @classmethod
    def err(cls, error):
        """Результат-помилка."""
        return cls(error=error)

    def is_ok(self):
        """Чи успішний результат."""
        return self._error is None

    def map(self, fn):
        """Застосовує fn до значення; помилку повертає без змін."""
        return Result.ok(fn(self._value)) if self.is_ok() else self

    def unwrap(self):
        """Повертає значення або кидає помилку."""
        if self.is_ok():
            return self._value
        if isinstance(self._error, BaseException):
            raise self._error
        raise RuntimeError(str(self._error))

    def unwrap_or(self, default):
        """Повертає значення або default."""
        return self._value if self.is_ok() else default

    def __repr__(self):
        """Технічне подання."""
        if self.is_ok():
            return f"Result.ok({self._value!r})"
        return f"Result.err({self._error!r})"


def safe_div(a, b):
    """Ділить a на b; ділення на нуль дає err."""
    if b == 0:
        return Result.err(ZeroDivisionError("Ділення на нуль"))
    return Result.ok(a / b)


def parse_int(s):
    """Перетворює рядок на ціле; помилка формату дає err."""
    try:
        return Result.ok(int(s))
    except ValueError as error:
        return Result.err(error)


def demo():
    """Показує ланцюжок із map."""
    print(parse_int("10").map(lambda x: x * 2), parse_int("abc"))
    print(safe_div(1, 0).unwrap_or(0), safe_div(6, 3).unwrap())


if __name__ == "__main__":
    demo()
