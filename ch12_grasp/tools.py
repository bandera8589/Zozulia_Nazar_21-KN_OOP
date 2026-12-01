"""Задача 12.5: High Cohesion — «клас-звалище» розбито на три."""
import re


class Stats:
    """Рахує статистику чисел."""

    @staticmethod
    def mean(values):
        """Середнє арифметичне."""
        if not values:
            raise ValueError("Порожній набір")
        return sum(values) / len(values)

    @staticmethod
    def median(values):
        """Медіана."""
        if not values:
            raise ValueError("Порожній набір")
        ordered = sorted(values)
        middle = len(ordered) // 2
        if len(ordered) % 2:
            return ordered[middle]
        return (ordered[middle - 1] + ordered[middle]) / 2


class TextTools:
    """Обробляє текстові рядки."""

    @staticmethod
    def slugify(text):
        """Перетворює текст на «slug» через дефіси."""
        return re.sub(r"[\W_]+", "-", text.lower()).strip("-")

    @staticmethod
    def word_count(text):
        """Кількість слів."""
        return len(text.split())


class Calendar:
    """Відповідає на календарні запитання."""

    DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    @staticmethod
    def is_leap(year):
        """Чи високосний рік."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @classmethod
    def days_in_month(cls, year, month):
        """Кількість днів у місяці."""
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути від 1 до 12")
        if month == 2 and cls.is_leap(year):
            return 29
        return cls.DAYS[month - 1]


def demo():
    """Показує три класи."""
    print(Stats.mean([1, 2, 3]), Stats.median([4, 1, 3, 2]))
    print(TextTools.slugify("Привіт, Світе!"), TextTools.word_count("а б в"))
    print(Calendar.is_leap(2024), Calendar.days_in_month(2024, 2))


if __name__ == "__main__":
    demo()
