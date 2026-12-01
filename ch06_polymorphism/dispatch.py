"""Задача 6.6: ситуативний поліморфізм через singledispatch."""
from functools import singledispatch


@singledispatch
def describe(x):
    """Опис значення невідомого типу."""
    return f"Об'єкт типу {type(x).__name__}"


@describe.register(int)
def _describe_int(x):
    """Опис цілого."""
    return f"Ціле число {x}"


@describe.register(float)
def _describe_float(x):
    """Опис дробового."""
    return f"Дробове число {x}"


@describe.register(str)
def _describe_str(x):
    """Опис рядка."""
    return f"Рядок довжини {len(x)}"


@describe.register(list)
def _describe_list(x):
    """Опис списку."""
    return f"Список із {len(x)} елементів"


@describe.register(dict)
def _describe_dict(x):
    """Опис словника."""
    return f"Словник із {len(x)} ключів"


class Calculator:
    """Калькулятор: числа додає, рядки склеює."""

    def add(self, *args):
        """Сума чисел або конкатенація рядків."""
        if all(isinstance(a, str) for a in args) and args:
            return "".join(args)
        if all(isinstance(a, (int, float)) for a in args):
            return sum(args)
        raise TypeError("Аргументи мають бути лише числами або лише рядками")


def demo():
    """Показує describe() і Calculator."""
    for value in (1, 2.5, "abc", [1, 2], {"a": 1}, (1, 2)):
        print(describe(value))
    calc = Calculator()
    print(calc.add(1, 2, 3.5), calc.add("a", "b", "c"))


if __name__ == "__main__":
    demo()
