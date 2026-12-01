"""Тести до задачі 11.4."""
import tempfile
import unittest
from pathlib import Path

from ch11_uml_solid.report import (
    CsvFormatter, ReportData, ReportService, TextFormatter)
from ch11_uml_solid.report_savers import FileSaver, MemorySaver


class TestReport(unittest.TestCase):
    """Тести розділених відповідальностей."""

    def test_data_only_computes(self):
        """ReportData рахує суму та середнє; порожні дані — нулі."""
        d = ReportData([1, 2, 3])
        self.assertEqual((d.total(), d.average()), (6, 2))
        empty = ReportData([])
        self.assertEqual((empty.total(), empty.average()), (0, 0))

    def test_formatters(self):
        """Два форматувальники для тих самих даних."""
        d = ReportData([1, 2, 3])
        self.assertEqual(TextFormatter().format(d), "Сума: 6; Середнє: 2.00")
        self.assertEqual(CsvFormatter().format(d), "sum,avg\n6,2.00")

    def test_service_with_memory_saver(self):
        """Сервіс зберігає результат у підставне сховище."""
        saver = MemorySaver()
        text = ReportService(TextFormatter(), saver).run(
            ReportData([4]), "r.txt")
        self.assertEqual(saver.saved, {"r.txt": text})

    def test_file_saver(self):
        """FileSaver реально пише файл."""
        with tempfile.TemporaryDirectory() as folder:
            FileSaver(folder).save("a.txt", "привіт")
            content = (Path(folder) / "a.txt").read_text(encoding="utf-8")
        self.assertEqual(content, "привіт")


if __name__ == "__main__":
    unittest.main()
