"""Тести до задачі 10.8."""
import unittest

from ch10_collections.tasks import Priority, Status, Task, by_status, next_task


class TestTasks(unittest.TestCase):
    """Тести задач."""

    def test_advance_chain(self):
        """todo → doing → done; далі — ValueError."""
        t = Task("A")
        t.advance()
        self.assertEqual(t.status, Status.DOING)
        t.advance()
        self.assertEqual(t.status, Status.DONE)
        with self.assertRaises(ValueError):
            t.advance()

    def test_priority_is_int(self):
        """IntEnum порівнюється як число."""
        self.assertTrue(Priority.HIGH > Priority.LOW)
        self.assertEqual(Priority.MEDIUM, 2)

    def test_by_status(self):
        """Фільтр за статусом."""
        done = Task("A", status=Status.DONE)
        tasks = [done, Task("B")]
        self.assertEqual(by_status(tasks, Status.DONE), [done])

    def test_next_task(self):
        """Найвищий пріоритет серед незавершених; None, якщо їх немає."""
        low = Task("low", Priority.LOW)
        high = Task("high", Priority.HIGH)
        done = Task("done", Priority.HIGH, Status.DONE)
        self.assertIs(next_task([low, done, high]), high)
        self.assertIsNone(next_task([done]))
        self.assertIsNone(next_task([]))

    def test_tie_takes_first(self):
        """При рівних пріоритетах береться перша."""
        a, b = Task("a"), Task("b")
        self.assertIs(next_task([a, b]), a)


if __name__ == "__main__":
    unittest.main()
