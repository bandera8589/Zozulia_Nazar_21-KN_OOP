"""Задача 11.7 (I): вузькі інтерфейси замість «товстого» Machine."""
from abc import ABC, abstractmethod


class Printer(ABC):
    """Вміє друкувати."""

    @abstractmethod
    def print_doc(self, text):
        """Друкує документ."""


class Scanner(ABC):
    """Вміє сканувати."""

    @abstractmethod
    def scan(self):
        """Повертає відсканований текст."""


class FaxSender(ABC):
    """Вміє надсилати факс."""

    @abstractmethod
    def send_fax(self, number, text):
        """Надсилає факс на номер."""


class OldPrinter(Printer):
    """Старий принтер: лише друк (без порожніх «заглушок»)."""

    def print_doc(self, text):
        """Друкує документ."""
        return f"OldPrinter друкує: {text}"


class MultiFunction(Printer, Scanner, FaxSender):
    """Багатофункціональний пристрій."""

    def print_doc(self, text):
        """Друкує документ."""
        return f"MFP друкує: {text}"

    def scan(self):
        """Сканує."""
        return "відскановано"

    def send_fax(self, number, text):
        """Надсилає факс."""
        return f"факс на {number}: {text}"


def run_print_job(printer, text):
    """Приймає лише те, що вміє друкувати."""
    if not isinstance(printer, Printer):
        raise TypeError("Потрібен пристрій, що вміє друкувати")
    return printer.print_doc(text)


def demo():
    """Показує друк на різних пристроях."""
    for device in (OldPrinter(), MultiFunction()):
        print(run_print_job(device, "звіт"))


if __name__ == "__main__":
    demo()
