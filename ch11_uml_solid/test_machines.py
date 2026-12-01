"""Тести до задачі 11.7."""
import unittest

from ch11_uml_solid.machines import (
    FaxSender, MultiFunction, OldPrinter, Printer, Scanner, run_print_job)


class TestMachines(unittest.TestCase):
    """Тести вузьких інтерфейсів."""

    def test_old_printer_only_prints(self):
        """OldPrinter не має зайвих методів."""
        old = OldPrinter()
        self.assertIsInstance(old, Printer)
        self.assertFalse(hasattr(old, "scan"))
        self.assertFalse(hasattr(old, "send_fax"))

    def test_multifunction_has_all(self):
        """MultiFunction реалізує всі три інтерфейси."""
        mfp = MultiFunction()
        for interface in (Printer, Scanner, FaxSender):
            self.assertIsInstance(mfp, interface)
        self.assertEqual(mfp.send_fax("123", "hi"), "факс на 123: hi")

    def test_run_print_job_accepts_printers(self):
        """Друк працює з обома пристроями."""
        self.assertIn("друкує: a", run_print_job(OldPrinter(), "a"))
        self.assertIn("друкує: a", run_print_job(MultiFunction(), "a"))

    def test_run_print_job_rejects_others(self):
        """Не принтер відхиляється."""
        with self.assertRaises(TypeError):
            run_print_job("не принтер", "a")

    def test_interfaces_abstract(self):
        """Інтерфейси створити не можна."""
        for interface in (Printer, Scanner, FaxSender):
            with self.assertRaises(TypeError):
                interface()


if __name__ == "__main__":
    unittest.main()
