"""Перевірки до задачі 12.7 (через assert)."""
import unittest

from ch12_grasp.invoices import Invoice, InvoiceRepository


class TestInvoices(unittest.TestCase):
    """Перевірки Pure Fabrication."""

    def test_save_and_find(self):
        """Збереження й пошук; відсутній номер — None."""
        repo = InvoiceRepository()
        repo.save(Invoice(1, 100))
        assert repo.find(1) == Invoice(1, 100)
        assert repo.find(2) is None

    def test_resave_replaces(self):
        """Повторний save того ж номера замінює запис."""
        repo = InvoiceRepository()
        repo.save(Invoice(1, 100))
        repo.save(Invoice(1, 150))
        assert repo.find(1).amount == 150
        assert repo.total_amount() == 150

    def test_total_amount(self):
        """Сума; порожнє сховище — 0."""
        repo = InvoiceRepository()
        assert repo.total_amount() == 0
        repo.save(Invoice(1, 10))
        repo.save(Invoice(2, 20))
        assert repo.total_amount() == 30

    def test_invoice_has_no_save(self):
        """Рахунок не вміє себе зберігати."""
        assert not hasattr(Invoice(1, 1), "save")


if __name__ == "__main__":
    unittest.main()
