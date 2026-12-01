"""Задача 2.5: налаштування зі значеннями за замовчуванням."""


class Config:
    """Налаштування: значення екземпляра, інакше — з defaults класу."""

    defaults = {"theme": "light", "language": "uk"}

    def __init__(self, settings=None):
        """Створює об'єкт зі своєю копією налаштувань."""
        self._settings = dict(settings or {})

    def set(self, key, value):
        """Задає значення лише для цього об'єкта."""
        self._settings[key] = value

    def get(self, key):
        """Повертає значення екземпляра або значення за замовчуванням."""
        if key in self._settings:
            return self._settings[key]
        return Config.defaults.get(key)


def demo():
    """Показує, що об'єкти не впливають один на одного."""
    a, b = Config({"theme": "dark"}), Config()
    a.set("language", "en")
    print(a.get("theme"), a.get("language"), "|", b.get("theme"),
          b.get("language"), b.get("unknown"))


if __name__ == "__main__":
    demo()
