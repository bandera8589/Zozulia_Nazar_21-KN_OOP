"""Задача 9.6: менеджери ресурсів."""
from contextlib import contextmanager


class Resource:
    """Ресурс як клас-менеджер контексту."""

    def __init__(self, name, log):
        """Створює ресурс; log — список для запису подій."""
        self.name = name
        self._log = log

    def __enter__(self):
        """Відкриває ресурс."""
        self._log.append(f"open {self.name}")
        return self

    def __exit__(self, exc_type, exc, traceback):
        """Закриває ресурс навіть при помилці; виняток не гасить."""
        self._log.append(f"close {self.name}")
        return False


@contextmanager
def opened(name, log):
    """Той самий ресурс через @contextmanager."""
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")


def demo():
    """Показує порядок закриття вкладених ресурсів."""
    log = []
    with Resource("a", log), opened("b", log):
        log.append("робота")
    print(log)


if __name__ == "__main__":
    demo()
