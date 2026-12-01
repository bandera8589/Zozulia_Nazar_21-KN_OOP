"""Тести до задачі 8.8."""
import unittest

from ch08_composition.components import (
    Attacker, Health, Mover, Orc, Rock, Tower, attack)


class TestComponents(unittest.TestCase):
    """Тести сутностей і компонентів."""

    def test_component_sets(self):
        """Набори компонентів різних сутностей."""
        self.assertTrue(all(Orc().has(c) for c in (Health, Mover, Attacker)))
        self.assertFalse(Tower().has(Mover))
        self.assertFalse(Rock().has(Attacker))

    def test_attack(self):
        """Атака зменшує здоров'я цілі."""
        orc, tower = Orc(), Tower()
        self.assertEqual(attack(orc, tower), 8)
        self.assertEqual(tower.get(Health).hp, 92)

    def test_attack_not_below_zero(self):
        """Здоров'я не опускається нижче нуля."""
        weak = Orc()
        weak.get(Health).hp = 3
        self.assertEqual(attack(Tower(), weak), 3)
        self.assertEqual(weak.get(Health).hp, 0)

    def test_attack_impossible(self):
        """Камінь не атакує."""
        with self.assertRaises(ValueError):
            attack(Rock(), Orc())

    def test_get_missing(self):
        """Відсутній компонент: KeyError."""
        with self.assertRaises(KeyError):
            Rock().get(Mover)


if __name__ == "__main__":
    unittest.main()
