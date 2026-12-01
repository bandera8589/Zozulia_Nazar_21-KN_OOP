"""Задача 8.10: поверхнева та глибока копії."""
import copy


class Song:
    """Змінюваний об'єкт «пісня»."""

    def __init__(self, title, artist):
        """Створює пісню."""
        self.title = title
        self.artist = artist


class Playlist:
    """Плейлист із піснями."""

    def __init__(self, songs=None):
        """Створює плейлист зі списку пісень."""
        self._songs = list(songs or [])

    def songs(self):
        """Пісні у вигляді кортежу."""
        return tuple(self._songs)

    def add(self, song):
        """Додає пісню."""
        self._songs.append(song)

    def shallow_copy(self):
        """Новий плейлист з тими самими об'єктами Song."""
        return Playlist(self._songs)

    def deep_copy(self):
        """Новий плейлист з копіями пісень."""
        return copy.deepcopy(self)


def demo():
    """Показує різницю між копіями."""
    original = Playlist([Song("Ой у лузі", "Народна")])
    shallow, deep = original.shallow_copy(), original.deep_copy()
    shallow.songs()[0].title = "ЗМІНЕНО"
    print(original.songs()[0].title, "|", deep.songs()[0].title)


if __name__ == "__main__":
    demo()
