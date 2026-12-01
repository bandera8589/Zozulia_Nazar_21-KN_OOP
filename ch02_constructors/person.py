"""Задача 2.8: людина з іменем і прізвищем."""


class Person:
    """Людина: ім'я та прізвище."""

    def __init__(self, first_name, last_name):
        """Створює людину; порожні імена не дозволяються."""
        if not first_name.strip() or not last_name.strip():
            raise ValueError("Ім'я та прізвище не можуть бути порожніми")
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()

    @classmethod
    def from_full_name(cls, text):
        """Створює людину з рядка «Ім'я Прізвище»."""
        parts = text.split()
        if len(parts) != 2:
            raise ValueError("Очікується рядок «Ім'я Прізвище»")
        return cls(*parts)

    def full_name(self):
        """Повертає «Ім'я Прізвище»."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Повертає ініціали, наприклад «І.К.»."""
        return f"{self.first_name[0]}.{self.last_name[0]}."


def demo():
    """Створює двох людей різними способами."""
    a, b = Person("Іван", "Коваль"), Person.from_full_name("Олена Шевчук")
    print(a.full_name(), a.initials(), "|", b.full_name(), b.initials())


if __name__ == "__main__":
    demo()
