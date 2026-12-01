"""Тести до задачі 10.1."""
import unittest
from dataclasses import asdict, replace

from ch10_collections.dataclasses_basics import Point, Student


class TestDataclasses(unittest.TestCase):
    """Тести Point і Student."""

    def test_eq_and_repr(self):
        """Автоматичні __eq__ та __repr__."""
        self.assertEqual(Point(1, 2), Point(1, 2))
        self.assertNotEqual(Point(1, 2), Point(2, 1))
        self.assertEqual(repr(Point(1, 2)), "Point(x=1, y=2)")

    def test_ordering(self):
        """order=True: сортування за полями по черзі."""
        points = [Point(2, 1), Point(1, 5), Point(1, 2)]
        self.assertEqual(sorted(points),
                         [Point(1, 2), Point(1, 5), Point(2, 1)])
        self.assertTrue(Point(1, 9) < Point(2, 0))

    def test_defaults_and_independent_lists(self):
        """Значення за замовчуванням; списки не спільні."""
        a, b = Student("A"), Student("B")
        a.grades.append(100)
        self.assertEqual((a.group, b.grades), ("КН-21", []))

    def test_asdict_and_replace(self):
        """asdict() і replace() (оригінал не змінюється)."""
        s = Student("A", grades=[5])
        self.assertEqual(asdict(s),
                         {"name": "A", "group": "КН-21", "grades": [5]})
        t = replace(s, group="КН-22")
        self.assertEqual((s.group, t.group), ("КН-21", "КН-22"))


if __name__ == "__main__":
    unittest.main()
