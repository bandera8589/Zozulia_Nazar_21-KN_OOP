"""Задача 8.2: комп'ютер складається з частин."""


class Part:
    """Комплектуюча: назва, характеристика, ціна."""

    kind = "Частина"

    def __init__(self, name, characteristic, price):
        """Створює комплектуючу з невід'ємною ціною."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.name = name
        self.characteristic = characteristic
        self.price = price

    def spec(self):
        """Рядок опису."""
        return f"{self.kind}: {self.name}, {self.characteristic}"


class CPU(Part):
    """Процесор."""

    kind = "CPU"


class RAM(Part):
    """Оперативна пам'ять."""

    kind = "RAM"


class Disk(Part):
    """Диск."""

    kind = "Disk"


class Computer:
    """Комп'ютер. Зв'язок із частинами — композиція: частини
    створює сам комп'ютер за переданими описами (назва, характеристика,
    ціна)."""

    def __init__(self, cpu, ram, disk):
        """Створює комп'ютер за трьома описами-кортежами."""
        self._parts = (CPU(*cpu), RAM(*ram), Disk(*disk))

    def total_price(self):
        """Сумарна ціна всіх частин."""
        return sum(part.price for part in self._parts)

    def spec(self):
        """Специфікація: по рядку на частину."""
        return "\n".join(part.spec() for part in self._parts)


def demo():
    """Показує специфікацію та ціну."""
    pc = Computer(("Ryzen 5", "6 ядер", 7000), ("Kingston", "16 ГБ", 2000),
                  ("Samsung", "512 ГБ SSD", 2500))
    print(pc.spec())
    print("Разом:", pc.total_price())


if __name__ == "__main__":
    demo()
