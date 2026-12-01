"""Задача 2.10: реєстр створених екземплярів."""


class Registry:
    """Об'єкт з ім'ям; клас зберігає список усіх екземплярів."""

    _instances = []

    def __init__(self, name):
        """Створює об'єкт і реєструє його."""
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls):
        """Повертає список усіх зареєстрованих об'єктів (копію)."""
        return list(cls._instances)

    @classmethod
    def find(cls, name):
        """Повертає перший об'єкт із заданим ім'ям або None."""
        for item in cls._instances:
            if item.name == name:
                return item
        return None

    @classmethod
    def clear(cls):
        """Очищає реєстр."""
        cls._instances.clear()


def demo():
    """Реєструє три об'єкти."""
    Registry.clear()
    Registry("a"), Registry("b"), Registry("c")
    print([r.name for r in Registry.all()], Registry.find("b").name)


if __name__ == "__main__":
    demo()
