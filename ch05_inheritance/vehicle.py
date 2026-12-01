"""Задача 5.2: транспортні засоби."""


class Vehicle:
    """Транспортний засіб: марка та швидкість."""

    def __init__(self, brand, speed):
        """Створює засіб; швидкість не від'ємна."""
        if speed < 0:
            raise ValueError("Швидкість не може бути від'ємною")
        self.brand = brand
        self.speed = speed

    def wheels(self):
        """Кількість коліс (у базовому класі невідома)."""
        return 0

    def describe(self):
        """Короткий опис."""
        return (f"{self.brand}, {self.speed} км/год, "
                f"коліс: {self.wheels()}")


class Car(Vehicle):
    """Легковий автомобіль."""

    def wheels(self):
        """Чотири колеса."""
        return 4


class Bike(Vehicle):
    """Велосипед."""

    def wheels(self):
        """Два колеса."""
        return 2


class Truck(Vehicle):
    """Вантажівка з вантажопідйомністю."""

    def __init__(self, brand, speed, capacity):
        """Створює вантажівку."""
        super().__init__(brand, speed)
        if capacity <= 0:
            raise ValueError("Вантажопідйомність має бути додатною")
        self.capacity = capacity

    def wheels(self):
        """Шість коліс."""
        return 6

    def describe(self):
        """Опис, розширений вантажопідйомністю."""
        return f"{super().describe()}, вантаж: {self.capacity} т"


def demo():
    """Показує describe() для різних засобів."""
    for v in (Car("Skoda", 180), Bike("Giant", 30), Truck("MAN", 90, 10)):
        print(v.describe())


if __name__ == "__main__":
    demo()
