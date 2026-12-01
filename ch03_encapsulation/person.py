"""Задача 3.3: людина з валідацією."""
ADULT_AGE = 18
MAX_AGE = 150


class Person:
    """Людина: ім'я та вік із перевіркою."""

    def __init__(self, name, age):
        """Створює людину."""
        self.name = name
        self.age = age

    @property
    def name(self):
        """Ім'я (непорожнє, без пробілів по краях)."""
        return self._name

    @name.setter
    def name(self, value):
        """Встановлює ім'я."""
        if not value or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def age(self):
        """Вік (0..150)."""
        return self._age

    @age.setter
    def age(self, value):
        """Встановлює вік."""
        if not 0 <= value <= MAX_AGE:
            raise ValueError("Вік має бути від 0 до 150")
        self._age = value

    @property
    def is_adult(self):
        """Чи повнолітня людина (лише читання)."""
        return self._age >= ADULT_AGE


def demo():
    """Показує валідацію та обчислювану властивість."""
    p = Person("  Іван ", 17)
    print(repr(p.name), p.is_adult)
    p.age = 18
    print(p.is_adult)


if __name__ == "__main__":
    demo()
