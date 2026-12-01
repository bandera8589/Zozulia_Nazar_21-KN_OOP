"""Задача 6.9: один набір елементів — різні формати."""
from html import escape


class Document:
    """Базовий рендерер; нащадки задають формат елементів."""

    def heading(self, text):
        """Формат заголовка."""
        raise NotImplementedError

    def paragraph(self, text):
        """Формат абзацу."""
        raise NotImplementedError

    def list(self, items):
        """Формат списку."""
        raise NotImplementedError

    def render(self, elements):
        """Перетворює елементи (вид, значення) на текст."""
        lines = []
        for kind, value in elements:
            if kind not in ("heading", "paragraph", "list"):
                raise ValueError(f"Невідомий елемент: {kind!r}")
            lines.append(getattr(self, kind)(value))
        return "\n".join(lines)


class PlainText(Document):
    """Простий текст."""

    def heading(self, text):
        """Заголовок великими літерами."""
        return text.upper()

    def paragraph(self, text):
        """Абзац без змін."""
        return text

    def list(self, items):
        """Список із дефісами."""
        return "\n".join(f"- {i}" for i in items)


class Markdown(Document):
    """Markdown."""

    def heading(self, text):
        """Заголовок «# ...»."""
        return f"# {text}"

    def paragraph(self, text):
        """Абзац без змін."""
        return text

    def list(self, items):
        """Список із зірочками."""
        return "\n".join(f"* {i}" for i in items)


class Html(Document):
    """HTML."""

    def heading(self, text):
        """Заголовок <h1>."""
        return f"<h1>{escape(text)}</h1>"

    def paragraph(self, text):
        """Абзац <p>."""
        return f"<p>{escape(text)}</p>"

    def list(self, items):
        """Список <ul>."""
        li = "".join(f"<li>{escape(i)}</li>" for i in items)
        return f"<ul>{li}</ul>"


def demo():
    """Показує один і той самий вміст у трьох форматах."""
    content = [("heading", "Звіт"), ("paragraph", "Усе добре."),
               ("list", ["a", "b"])]
    for renderer in (PlainText(), Markdown(), Html()):
        print(renderer.render(content), end="\n---\n")


if __name__ == "__main__":
    demo()
