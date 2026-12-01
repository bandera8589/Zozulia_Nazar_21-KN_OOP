"""Задача 6.5: форматувальники тексту та конвеєр."""


class TextFormatter:
    """Базовий форматувальник."""

    def format(self, s):
        """Повертає змінений рядок."""
        raise NotImplementedError


class UpperFormatter(TextFormatter):
    """Великі літери."""

    def format(self, s):
        """Переводить у верхній регістр."""
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Зворотний порядок символів."""

    def format(self, s):
        """Розвертає рядок."""
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли по краях."""

    def format(self, s):
        """Відкидає пробіли по краях."""
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками."""

    def __init__(self, words):
        """Створює цензора для списку слів."""
        self.words = [w.lower() for w in words]

    def format(self, s):
        """Замінює слова з переліку (без урахування регістру)."""
        parts = s.split(" ")
        return " ".join("*" * len(p) if p.lower() in self.words else p
                        for p in parts)


class Pipeline:
    """Послідовно застосовує форматувальники."""

    def __init__(self, formatters):
        """Створює конвеєр зі списку форматувальників."""
        self.formatters = list(formatters)

    def run(self, s):
        """Пропускає рядок через усі форматувальники."""
        for formatter in self.formatters:
            s = formatter.format(s)
        return s


def demo():
    """Показує конвеєр."""
    pipe = Pipeline([TrimFormatter(), CensorFormatter(["лихо"]),
                     UpperFormatter()])
    print(pipe.run("  це Лихо не страшне "))


if __name__ == "__main__":
    demo()
