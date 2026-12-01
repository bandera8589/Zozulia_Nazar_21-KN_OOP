"""Тести до задачі 8.4."""
import unittest

from ch08_composition.team import Employee, Team


class TestTeam(unittest.TestCase):
    """Тести зв'язку «багато до багатьох»."""

    def setUp(self):
        """Готує працівників і команди."""
        self.ivan = Employee("Іван", 100)
        self.olena = Employee("Олена", 200)
        self.a, self.b = Team("A"), Team("B")

    def test_both_sides_updated(self):
        """add_member оновлює обидва боки."""
        self.a.add_member(self.ivan)
        self.assertEqual(self.a.members, [self.ivan])
        self.assertEqual(self.ivan.teams, [self.a])

    def test_multiple_teams_and_salary(self):
        """Працівник у кількох командах; сума зарплат."""
        self.a.add_member(self.ivan)
        self.b.add_member(self.ivan)
        self.b.add_member(self.olena)
        self.assertEqual(len(self.ivan.teams), 2)
        self.assertEqual((self.a.total_salary(), self.b.total_salary()),
                         (100, 300))

    def test_remove(self):
        """remove_member оновлює обидва боки."""
        self.a.add_member(self.ivan)
        self.a.remove_member(self.ivan)
        self.assertEqual((self.a.members, self.ivan.teams), ([], []))
        self.assertEqual(self.a.total_salary(), 0)

    def test_invalid_operations(self):
        """Дублікат і видалення відсутнього відхиляються."""
        self.a.add_member(self.ivan)
        with self.assertRaises(ValueError):
            self.a.add_member(self.ivan)
        with self.assertRaises(ValueError):
            self.a.remove_member(self.olena)

    def test_returned_lists_are_copies(self):
        """Зміна поверненого списку не ламає зв'язок."""
        self.a.add_member(self.ivan)
        self.a.members.clear()
        self.ivan.teams.clear()
        self.assertEqual(len(self.a.members), 1)


if __name__ == "__main__":
    unittest.main()
