"""Задача 11.4 (S): звіт розділено на дані, форматування та збереження."""
from abc import ABC, abstractmethod

from ch11_uml_solid.report_savers import MemorySaver


class ReportData:
    """Лише обчислення статистики."""

    def __init__(self, values):
        """Створює набір даних."""
        self.values = list(values)

    def total(self):
        """Сума значень."""
        return sum(self.values)

    def average(self):
        """Середнє (0 для порожнього набору)."""
        return self.total() / len(self.values) if self.values else 0


class Formatter(ABC):
    """Лише форматування даних у текст."""

    @abstractmethod
    def format(self, data):
        """Повертає текст звіту."""


class TextFormatter(Formatter):
    """Звичайний текст."""

    def format(self, data):
        """Рядок «Сума: …; Середнє: …»."""
        return f"Сума: {data.total()}; Середнє: {data.average():.2f}"


class CsvFormatter(Formatter):
    """CSV (додано без змін існуючих класів)."""

    def format(self, data):
        """Два рядки: заголовок і значення."""
        return f"sum,avg\n{data.total()},{data.average():.2f}"


class ReportService:
    """Оркеструє три відповідальності."""

    def __init__(self, formatter, saver):
        """Приймає форматувальник і збирач."""
        self._formatter = formatter
        self._saver = saver

    def run(self, data, name):
        """Форматує дані та зберігає; повертає текст."""
        text = self._formatter.format(data)
        self._saver.save(name, text)
        return text


def demo():
    """Показує різні форматувальники."""
    saver = MemorySaver()
    data = ReportData([1, 2, 3])
    ReportService(TextFormatter(), saver).run(data, "r.txt")
    ReportService(CsvFormatter(), saver).run(data, "r.csv")
    print(saver.saved)


if __name__ == "__main__":
    demo()
