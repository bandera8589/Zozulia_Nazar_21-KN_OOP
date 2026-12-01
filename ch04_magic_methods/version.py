"""Задача 4.8: версія програмного забезпечення."""
from functools import total_ordering


@total_ordering
class Version:
    """Версія вигляду «1.2.10» із числовим порівнянням компонентів."""

    def __init__(self, text):
        """Розбирає рядок версії."""
        parts = text.split(".")
        if not all(p.isdigit() for p in parts):
            raise ValueError(f"Некоректна версія: {text!r}")
        self._parts = tuple(int(p) for p in parts)

    def _key(self):
        """Ключ порівняння без кінцевих нулів (1.2 == 1.2.0)."""
        parts = list(self._parts)
        while parts and parts[-1] == 0:
            parts.pop()
        return tuple(parts)

    def __eq__(self, other):
        """Рівність версій."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() == other._key()

    def __lt__(self, other):
        """Менше (решта порівнянь — через total_ordering)."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() < other._key()

    def __hash__(self):
        """Хеш, узгоджений із рівністю."""
        return hash(self._key())

    def __repr__(self):
        """Технічне подання."""
        return f"Version({str(self)!r})"

    def __str__(self):
        """Версія у вигляді рядка."""
        return ".".join(map(str, self._parts))


def demo():
    """Показує порівняння та сортування."""
    raw = ["1.2.10", "1.2.9", "1.10", "1.2"]
    print([str(v) for v in sorted(Version(t) for t in raw)])
    print(Version("1.2") == Version("1.2.0"))


if __name__ == "__main__":
    demo()
