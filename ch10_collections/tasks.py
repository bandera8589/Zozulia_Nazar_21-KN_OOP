"""Задача 10.8: Enum, IntEnum та dataclass Task."""
from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Статус задачі."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Пріоритет (можна порівнювати як числа)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


NEXT_STATUS = {Status.TODO: Status.DOING, Status.DOING: Status.DONE}


@dataclass
class Task:
    """Задача з назвою, пріоритетом і статусом."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self):
        """Переводить на наступний статус; для done — ValueError."""
        if self.status not in NEXT_STATUS:
            raise ValueError("Задачу вже виконано")
        self.status = NEXT_STATUS[self.status]


def by_status(tasks, status):
    """Задачі із заданим статусом."""
    return [t for t in tasks if t.status == status]


def next_task(tasks):
    """Незавершена задача з найвищим пріоритетом (або None)."""
    open_tasks = [t for t in tasks if t.status != Status.DONE]
    return max(open_tasks, key=lambda t: t.priority, default=None)


def demo():
    """Показує ведення задач."""
    tasks = [Task("A", Priority.LOW), Task("B", Priority.HIGH),
             Task("C", Priority.MEDIUM)]
    tasks[1].advance()
    print(next_task(tasks).title, len(by_status(tasks, Status.DOING)))


if __name__ == "__main__":
    demo()
