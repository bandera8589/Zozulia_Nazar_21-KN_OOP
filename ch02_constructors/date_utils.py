"""Задача 2.3: дата."""

DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


class Date:
    """Дата: рік, місяць, день."""

    def __init__(self, year, month, day):
        """Створює дату; некоректна дата — ValueError."""
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути від 1 до 12")
        self.year = year
        self.month = month
        if not 1 <= day <= self.days_in_month():
            raise ValueError("Некоректний день місяця")
        self.day = day

    @classmethod
    def from_string(cls, text):
        """Створює дату з рядка «РРРР-ММ-ДД»."""
        try:
            year, month, day = (int(p) for p in text.split("-"))
        except ValueError:
            raise ValueError(f"Некоректний формат дати: {text!r}") from None
        return cls(year, month, day)

    @staticmethod
    def is_leap(year):
        """Повертає True для високосного року."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self):
        """Повертає кількість днів у місяці цієї дати."""
        if self.month == 2 and Date.is_leap(self.year):
            return 29
        return DAYS[self.month - 1]


def demo():
    """Показує кілька дат."""
    a, b = Date(2024, 2, 1), Date.from_string("2023-02-10")
    print(a.days_in_month(), b.days_in_month(), Date.is_leap(1900))


if __name__ == "__main__":
    demo()
