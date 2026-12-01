"""Перевірки до задачі 12.5 (через assert)."""
import unittest

from ch12_grasp.tools import Calendar, Stats, TextTools


class TestTools(unittest.TestCase):
    """Перевірки трьох зв'язних класів."""

    def test_stats(self):
        """Середнє та медіана (непарна й парна кількість)."""
        assert Stats.mean([1, 2, 3]) == 2
        assert Stats.median([3, 1, 2]) == 2
        assert Stats.median([4, 1, 3, 2]) == 2.5

    def test_text_tools(self):
        """slugify та кількість слів."""
        assert TextTools.slugify("  Hello,  World! ") == "hello-world"
        assert TextTools.slugify("Привіт, Світе!") == "привіт-світе"
        assert TextTools.word_count("") == 0
        assert TextTools.word_count("а б  в") == 3

    def test_calendar(self):
        """Високосні роки та дні в місяці."""
        assert Calendar.is_leap(2000) and not Calendar.is_leap(1900)
        assert Calendar.days_in_month(2024, 2) == 29
        assert Calendar.days_in_month(2023, 2) == 28

    def test_empty_and_invalid(self):
        """Порожні дані й некоректний місяць."""
        for action in (lambda: Stats.mean([]), lambda: Stats.median([]),
                       lambda: Calendar.days_in_month(2024, 13)):
            try:
                action()
            except ValueError:
                continue
            raise AssertionError("очікувався ValueError")


if __name__ == "__main__":
    unittest.main()
