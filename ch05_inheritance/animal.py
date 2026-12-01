"""Задача 5.1: тварини."""


class Animal:
    """Тварина з іменем; звук визначають нащадки."""

    def __init__(self, name):
        """Створює тварину."""
        self.name = name

    def speak(self):
        """Звук тварини (у базовому класі — тиша)."""
        return "..."

    def intro(self):
        """Представлення; використовує speak() нащадка."""
        return f"{self.name} каже: {self.speak()}"


class Dog(Animal):
    """Собака."""

    def speak(self):
        """Гавкає."""
        return "Гав!"


class Cat(Animal):
    """Кіт."""

    def speak(self):
        """Нявкає."""
        return "Няв!"


class Cow(Animal):
    """Корова."""

    def speak(self):
        """Мукає."""
        return "Му!"


def demo():
    """Показує поліморфну поведінку intro()."""
    for animal in (Dog("Рекс"), Cat("Мурка"), Cow("Зірка"), Animal("X")):
        print(animal.intro())


if __name__ == "__main__":
    demo()
