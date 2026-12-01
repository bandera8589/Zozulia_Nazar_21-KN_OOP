"""Задача 6.10: персонажі гри та битва."""
import itertools

MAX_ROUNDS = 1000


class Character:
    """Базовий персонаж."""

    def attack(self):
        """Повертає завдану шкоду (реалізують нащадки)."""
        raise NotImplementedError


class Warrior(Character):
    """Воїн: стабільна шкода."""

    DAMAGE = 10

    def attack(self):
        """Завдає 10 шкоди."""
        return self.DAMAGE


class Mage(Character):
    """Маг: сильний удар коштує ману, без мани б'є слабо."""

    SPELL_COST, SPELL_DAMAGE, WEAK_DAMAGE = 10, 25, 3

    def __init__(self, mana):
        """Створює мага із запасом мани."""
        if mana < 0:
            raise ValueError("Мана не може бути від'ємною")
        self.mana = mana

    def attack(self):
        """Заклинання або слабкий удар."""
        if self.mana >= self.SPELL_COST:
            self.mana -= self.SPELL_COST
            return self.SPELL_DAMAGE
        return self.WEAK_DAMAGE


class Archer(Character):
    """Лучник: промах визначає функція-«кубик»."""

    DAMAGE, MISS_CHANCE = 15, 0.3

    def __init__(self, roll):
        """roll() повертає число від 0 до 1."""
        self._roll = roll

    def attack(self):
        """Промах, якщо кубик випав нижче шансу промаху."""
        return 0 if self._roll() < self.MISS_CHANCE else self.DAMAGE


def battle(team, hp):
    """Скільки раундів потрібно команді, щоб знищити ворога з hp."""
    for rounds in itertools.count(1):
        hp -= sum(member.attack() for member in team)
        if hp <= 0:
            return rounds
        if rounds >= MAX_ROUNDS:
            raise RuntimeError("Команда не здатна перемогти")


def demo():
    """Показує битву команди з ворогом."""
    team = [Warrior(), Mage(20), Archer(lambda: 0.9)]
    print("Раундів:", battle(team, 100))


if __name__ == "__main__":
    demo()
