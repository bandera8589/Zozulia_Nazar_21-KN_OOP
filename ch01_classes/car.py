"""Задача 1.9: автомобіль."""


class Car:
    """Автомобіль із баком і витратою пального на 100 км."""

    def __init__(self, brand, tank_size, consumption):
        """Створює автомобіль із порожнім баком."""
        if tank_size <= 0 or consumption <= 0:
            raise ValueError("Бак і витрата мають бути додатними")
        self.brand = brand
        self.tank_size = tank_size
        self.consumption = consumption
        self.fuel = 0.0

    def refuel(self, liters):
        """Заправляє бак (не більше його місткості)."""
        if liters < 0:
            raise ValueError("Не можна заправити від'ємну кількість")
        self.fuel = min(self.tank_size, self.fuel + liters)

    def range_left(self):
        """Повертає, скільки км можна проїхати на залишку пального."""
        return self.fuel / self.consumption * 100

    def drive(self, km):
        """Їде km км; повертає фактично пройдену відстань."""
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        distance = min(km, self.range_left())
        self.fuel -= distance * self.consumption / 100
        return distance


def demo():
    """Показує незалежність двох автомобілів."""
    a, b = Car("Skoda", 50, 6), Car("Lada", 40, 8)
    a.refuel(30)
    print(a.drive(1000), a.range_left(), "|", b.range_left())


if __name__ == "__main__":
    demo()
