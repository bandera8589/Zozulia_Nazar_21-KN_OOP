"""Тести до задачі 6.10."""
import unittest

from ch06_polymorphism.characters import Archer, Mage, Warrior, battle


class TestCharacters(unittest.TestCase):
    """Тести персонажів і битви."""

    def test_warrior(self):
        """Воїн завжди б'є однаково."""
        self.assertEqual(Warrior().attack(), 10)

    def test_mage_runs_out_of_mana(self):
        """Маг витрачає ману, потім б'є слабо."""
        m = Mage(20)
        self.assertEqual([m.attack() for _ in range(3)], [25, 25, 3])
        self.assertEqual(m.mana, 0)

    def test_archer_dice(self):
        """Промах і влучання визначає «кубик»."""
        self.assertEqual(Archer(lambda: 0.1).attack(), 0)
        self.assertEqual(Archer(lambda: 0.9).attack(), 15)
        self.assertEqual(Archer(lambda: 0.3).attack(), 15)

    def test_battle_rounds(self):
        """Кількість раундів для змішаної команди."""
        team = [Warrior(), Archer(lambda: 0.9)]
        self.assertEqual(battle(team, 100), 4)
        self.assertEqual(battle(team, 25), 1)

    def test_battle_with_mage_weakening(self):
        """Маг із мані на один удар: 25, далі по 3."""
        self.assertEqual(battle([Mage(10)], 32), 4)
        self.assertEqual(battle([Mage(10)], 31), 3)

    def test_battle_cannot_win(self):
        """Команда без шкоди не може перемогти."""
        with self.assertRaises(RuntimeError):
            battle([Archer(lambda: 0.0)], 10)

    def test_invalid_mana(self):
        """Від'ємна мана відхиляється."""
        with self.assertRaises(ValueError):
            Mage(-1)


if __name__ == "__main__":
    unittest.main()
