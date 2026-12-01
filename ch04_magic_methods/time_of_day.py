"""Задача 4.3: час (години, хвилини, секунди)."""
from functools import total_ordering

SECONDS_IN_HOUR = 3600
SECONDS_IN_MINUTE = 60


@total_ordering
class Time:
    """Проміжок часу з нормалізацією (1:70:70 → 02:11:10)."""

    def __init__(self, hours=0, minutes=0, seconds=0):
        """Створює час із невід'ємних цілих."""
        parts = (hours, minutes, seconds)
        if any(not isinstance(p, int) or p < 0 for p in parts):
            raise ValueError("Компоненти — невід'ємні цілі числа")
        self._total = (hours * SECONDS_IN_HOUR
                       + minutes * SECONDS_IN_MINUTE + seconds)

    @classmethod
    def from_seconds(cls, total):
        """Створює час із загальної кількості секунд."""
        return cls(0, 0, total)

    @property
    def total_seconds(self):
        """Загальна кількість секунд."""
        return self._total

    def __add__(self, other):
        """Сума двох часів."""
        if not isinstance(other, Time):
            return NotImplemented
        return Time.from_seconds(self._total + other._total)

    def __sub__(self, other):
        """Різниця; результат не може бути від'ємним."""
        if not isinstance(other, Time):
            return NotImplemented
        if other._total > self._total:
            raise ValueError("Різниця не може бути від'ємною")
        return Time.from_seconds(self._total - other._total)

    def __eq__(self, other):
        """Рівність."""
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        """Менше."""
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self):
        """Хеш за секундами."""
        return hash(self._total)

    def __str__(self):
        """Формат ГГ:ХХ:СС."""
        hours, rest = divmod(self._total, SECONDS_IN_HOUR)
        minutes, seconds = divmod(rest, SECONDS_IN_MINUTE)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def __repr__(self):
        """Технічне подання."""
        return f"Time.from_seconds({self._total})"


def demo():
    """Показує нормалізацію та операції."""
    a, b = Time(1, 70, 70), Time(0, 30, 0)
    print(a, b, a + b, a - b, a > b, len({Time(0, 1), Time(0, 0, 60)}))


if __name__ == "__main__":
    demo()
