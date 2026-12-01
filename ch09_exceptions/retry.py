"""Задача 9.4: повторні спроби."""


class RetryError(Exception):
    """Усі спроби вичерпано."""

    def __init__(self, errors):
        """Зберігає список усіх помилок."""
        super().__init__(f"Не вдалося за {len(errors)} спроб")
        self.errors = errors


def retry(fn, attempts, exceptions):
    """Викликає fn до першого успіху; помилки з exceptions повторює."""
    if attempts < 1:
        raise ValueError("Спроб має бути щонайменше одна")
    errors = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)
    raise RetryError(errors)


class Flaky:
    """«Нестабільна» функція: перші fail_times викликів падають."""

    def __init__(self, fail_times):
        """Задає, скільки разів функція впаде."""
        self.fail_times = fail_times
        self.calls = 0

    def __call__(self):
        """Падає з ConnectionError або повертає «ok»."""
        self.calls += 1
        if self.calls <= self.fail_times:
            raise ConnectionError(f"збій №{self.calls}")
        return "ok"


def demo():
    """Показує успіх після збоїв і вичерпання спроб."""
    print(retry(Flaky(2), 3, ConnectionError))
    try:
        retry(Flaky(5), 3, ConnectionError)
    except RetryError as error:
        print(error, [str(e) for e in error.errors])


if __name__ == "__main__":
    demo()
