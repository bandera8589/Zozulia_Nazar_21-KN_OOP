"""Задача 8.1: автомобіль має двигун (композиція)."""


class Engine:
    """Двигун: потужність і стан."""

    def __init__(self, power):
        """Створює вимкнений двигун."""
        if power <= 0:
            raise ValueError("Потужність має бути додатною")
        self.power = power
        self.running = False

    def start(self):
        """Запускає двигун."""
        self.running = True

    def stop(self):
        """Зупиняє двигун."""
        self.running = False


class Car:
    """Автомобіль. Зв'язок із Engine — композиція: двигун створює
    і повністю контролює сам автомобіль."""

    def __init__(self, brand, power):
        """Створює автомобіль із власним двигуном."""
        self.brand = brand
        self._engine = Engine(power)
        self._mileage = 0

    @property
    def mileage(self):
        """Пробіг, км (лише читання)."""
        return self._mileage

    @property
    def is_running(self):
        """Чи запущений двигун."""
        return self._engine.running

    def start(self):
        """Делегує запуск двигуну."""
        self._engine.start()

    def stop(self):
        """Делегує зупинку двигуну."""
        self._engine.stop()

    def drive(self, km):
        """Їде km км лише при запущеному двигуні."""
        if not self._engine.running:
            raise RuntimeError("Двигун не запущений")
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        self._mileage += km


def demo():
    """Показує поїздку."""
    car = Car("Skoda", 110)
    car.start()
    car.drive(25)
    car.stop()
    print(car.mileage, car.is_running)


if __name__ == "__main__":
    demo()
