"""Задача 6.7: медіа та черга відтворення."""


class Media:
    """Базовий медіафайл із назвою й тривалістю в секундах."""

    def __init__(self, title, seconds):
        """Створює медіа з додатною тривалістю."""
        if seconds <= 0:
            raise ValueError("Тривалість має бути додатною")
        self.title = title
        self._seconds = seconds

    def duration(self):
        """Тривалість у секундах."""
        return self._seconds

    def play(self):
        """Рядок про відтворення (реалізують нащадки)."""
        raise NotImplementedError


class Song(Media):
    """Пісня."""

    def play(self):
        """Відтворює пісню."""
        return f"Грає пісня «{self.title}»"


class Podcast(Media):
    """Подкаст."""

    def play(self):
        """Відтворює подкаст."""
        return f"Слухаємо подкаст «{self.title}»"


class Video(Media):
    """Відео; тривалість відео враховує 5 с заставки."""

    INTRO = 5

    def duration(self):
        """Тривалість разом із заставкою."""
        return super().duration() + self.INTRO

    def play(self):
        """Відтворює відео."""
        return f"Дивимось відео «{self.title}»"


class MediaQueue:
    """Черга медіа."""

    def __init__(self):
        """Створює порожню чергу."""
        self._items = []

    def add(self, media):
        """Додає медіа в кінець черги."""
        self._items.append(media)

    def total_duration(self):
        """Загальна тривалість черги."""
        return sum(m.duration() for m in self._items)

    def play_all(self):
        """Відтворює все по черзі; повертає список рядків."""
        return [m.play() for m in self._items]


def demo():
    """Показує чергу з різними медіа."""
    q = MediaQueue()
    for m in (Song("Ой у лузі", 180), Podcast("Новини", 600),
              Video("Кліп", 200)):
        q.add(m)
    print(q.play_all(), q.total_duration())


if __name__ == "__main__":
    demo()
