"""Задача 8.8: сутності з компонентів («композиція замість спадкування»)."""


class Health:
    """Компонент здоров'я."""

    def __init__(self, hp):
        """Створює здоров'я."""
        self.hp = hp


class Mover:
    """Компонент руху."""

    def __init__(self, speed):
        """Створює рух зі швидкістю."""
        self.speed = speed


class Attacker:
    """Компонент атаки."""

    def __init__(self, damage):
        """Створює атаку з шкодою."""
        self.damage = damage


class Entity:
    """Сутність — набір компонентів за типом."""

    def __init__(self, name, *components):
        """Створює сутність із компонентами."""
        self.name = name
        self._components = {type(c): c for c in components}

    def has(self, component_type):
        """Чи є компонент заданого типу."""
        return component_type in self._components

    def get(self, component_type):
        """Повертає компонент (KeyError, якщо його немає)."""
        return self._components[component_type]


class Orc(Entity):
    """Орк: здоров'я, рух, атака."""

    def __init__(self):
        """Створює орка."""
        super().__init__("Орк", Health(30), Mover(2), Attacker(8))


class Tower(Entity):
    """Вежа: здоров'я та атака (не рухається)."""

    def __init__(self):
        """Створює вежу."""
        super().__init__("Вежа", Health(100), Attacker(5))


class Rock(Entity):
    """Камінь: лише здоров'я."""

    def __init__(self):
        """Створює камінь."""
        super().__init__("Камінь", Health(50))


def attack(attacker, target):
    """Завдає шкоду, якщо в атакуючого є Attacker, а в цілі — Health."""
    if not attacker.has(Attacker) or not target.has(Health):
        raise ValueError("Атака неможлива")
    health = target.get(Health)
    dealt = min(attacker.get(Attacker).damage, health.hp)
    health.hp -= dealt
    return dealt


def demo():
    """Показує бій орка й вежі."""
    orc, tower = Orc(), Tower()
    print(attack(orc, tower), tower.get(Health).hp, orc.has(Mover),
          tower.has(Mover))


if __name__ == "__main__":
    demo()
