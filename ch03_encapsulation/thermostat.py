"""Задача 3.6: термостат із обмеженням (clamp) значення."""


class Thermostat:
    """Цільова температура завжди лежить у [min_t, max_t]."""

    def __init__(self, min_t, max_t):
        """Створює термостат; початкова ціль — мінімум."""
        if min_t >= max_t:
            raise ValueError("min_t має бути меншим за max_t")
        self._min = min_t
        self._max = max_t
        self._target = min_t

    @property
    def target(self):
        """Цільова температура."""
        return self._target

    @target.setter
    def target(self, value):
        """Обмежує значення діапазоном замість помилки."""
        self._target = max(self._min, min(self._max, value))

    def heating_needed(self, current):
        """Чи потрібне опалення при поточній температурі."""
        return current < self._target


def demo():
    """Показує обмеження значення."""
    t = Thermostat(10, 30)
    t.target = 50
    print(t.target, t.heating_needed(20))
    t.target = 0
    print(t.target, t.heating_needed(20))


if __name__ == "__main__":
    demo()
