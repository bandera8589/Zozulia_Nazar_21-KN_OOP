"""Задача 10.1: основи @dataclass."""
from dataclasses import asdict, dataclass, field, replace


@dataclass(order=True)
class Point:
    """Точка; порівнюється за (x, y)."""

    x: float
    y: float


@dataclass
class Student:
    """Студент зі списком оцінок (власним для кожного об'єкта)."""

    name: str
    group: str = "КН-21"
    grades: list = field(default_factory=list)


def demo():
    """Показує автоматичні методи dataclass."""
    points = [Point(2, 1), Point(1, 5), Point(1, 2)]
    print(sorted(points), Point(1, 2) == Point(1, 2))
    s = Student("Іван", grades=[90, 80])
    print(s, asdict(s), replace(s, group="КН-22"))


if __name__ == "__main__":
    demo()
