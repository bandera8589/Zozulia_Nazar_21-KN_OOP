"""Перевірки до задачі 12.2 (через assert)."""
import unittest

from ch12_grasp.course import Course


def raises_value_error(action):
    """Повертає True, якщо action() кидає ValueError."""
    try:
        action()
    except ValueError:
        return True
    return False


class TestCourse(unittest.TestCase):
    """Перевірки Creator."""

    def test_enroll_and_students_tuple(self):
        """Записані студенти повертаються кортежем."""
        c = Course("ООП", 2)
        c.enroll("Іван")
        assert c.students() == ("Іван",)
        assert isinstance(c.students(), tuple)

    def test_duplicate_and_overflow(self):
        """Дублікат і переповнення — ValueError."""
        c = Course("ООП", 1)
        c.enroll("Іван")
        assert raises_value_error(lambda: c.enroll("Іван"))
        assert raises_value_error(lambda: c.enroll("Олена"))
        assert len(c.students()) == 1

    def test_capacity_boundary(self):
        """Межа місткості: останнє місце можна зайняти."""
        c = Course("ООП", 2)
        c.enroll("А")
        c.enroll("Б")
        assert len(c.students()) == 2
        assert raises_value_error(lambda: Course("X", 0))


if __name__ == "__main__":
    unittest.main()
