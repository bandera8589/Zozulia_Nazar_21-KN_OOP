"""Задача 4.7: плейлист."""


class Playlist:
    """Плейлист пісень (рядків)."""

    def __init__(self, songs=None):
        """Створює плейлист зі списку пісень."""
        self._songs = list(songs or [])

    def __len__(self):
        """Кількість пісень."""
        return len(self._songs)

    def __getitem__(self, index):
        """Пісня за індексом; зріз повертає новий Playlist."""
        if isinstance(index, slice):
            return Playlist(self._songs[index])
        return self._songs[index]

    def __contains__(self, song):
        """Чи є пісня в плейлисті."""
        return song in self._songs

    def __iter__(self):
        """Обхід пісень."""
        return iter(self._songs)

    def __bool__(self):
        """Плейлист «істинний», якщо не порожній."""
        return len(self._songs) > 0

    def __add__(self, other):
        """Об'єднання двох плейлистів у новий."""
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(self._songs + other._songs)

    def __iadd__(self, song):
        """playlist += пісня — додає пісню в кінець."""
        if not isinstance(song, str):
            return NotImplemented
        self._songs.append(song)
        return self

    def __repr__(self):
        """Технічне подання."""
        return f"Playlist({self._songs!r})"


def demo():
    """Показує контейнерні методи."""
    p = Playlist(["A", "B"])
    p += "C"
    q = p + Playlist(["D"])
    print(len(p), p[0], p[1:], "C" in p, bool(Playlist()), list(q))


if __name__ == "__main__":
    demo()
