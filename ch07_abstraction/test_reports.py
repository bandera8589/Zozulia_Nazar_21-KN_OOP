"""Тести до задачі 7.2."""
import unittest

from ch07_abstraction.reports import InventoryReport, Report, SalesReport


class TestReports(unittest.TestCase):
    """Тести звітів."""

    def test_abstract(self):
        """Report() створити не можна."""
        with self.assertRaises(TypeError):
            Report()

    def test_sales_report(self):
        """Підвал показує суму."""
        text = SalesReport({"a": 10, "b": 5}).build()
        self.assertEqual(text, "=== Продажі ===\na: 10\nb: 5\nРазом: 15")

    def test_inventory_default_footer(self):
        """Підвал за замовчуванням."""
        text = InventoryReport(["x"]).build()
        self.assertEqual(text.splitlines()[-1], "--- кінець звіту ---")

    def test_empty(self):
        """Граничний випадок: порожні дані."""
        self.assertEqual(SalesReport({}).build(),
                         "=== Продажі ===\nРазом: 0")
        self.assertEqual(len(InventoryReport([]).build().splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
