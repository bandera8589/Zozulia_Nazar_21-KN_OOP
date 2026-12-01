"""Задача 7.4: транспорт з абстрактною властивістю."""
from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Транспорт: max_speed задають нащадки."""

    @property
    @abstractmethod
    def max_speed(self):
        """Максимальна швидкість, км/год."""

    def travel_time(self, km):
        """Час у дорозі в годинах."""
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        return km / self.max_speed


class Car(Vehicle):
    """Автомобіль."""

    @property
    def max_speed(self):
        """180 км/год."""
        return 180


class Bicycle(Vehicle):
    """Велосипед."""

    @property
    def max_speed(self):
        """25 км/год."""
        return 25


class Plane(Vehicle):
    """Літак."""

    @property
    def max_speed(self):
        """800 км/год."""
        return 800


def demo():
    """Показує час у дорозі на 400 км."""
    for v in (Car(), Bicycle(), Plane()):
        print(type(v).__name__, round(v.travel_time(400), 2), "год")


if __name__ == "__main__":
    demo()
