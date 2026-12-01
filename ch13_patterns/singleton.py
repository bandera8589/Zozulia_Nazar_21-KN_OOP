"""Задача 13.1: патерн Singleton."""


class AppConfig:
    """Singleton: скільки б разів не створювали AppConfig(), усі
    змінні вказують на один об'єкт із спільними налаштуваннями."""

    _instance = None

    def __new__(cls):
        """Створює об'єкт лише при першому виклику."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._settings = {}
        return cls._instance

    def set(self, key, value):
        """Задає налаштування."""
        self._settings[key] = value

    def get(self, key, default=None):
        """Повертає налаштування або default."""
        return self._settings.get(key, default)

    @classmethod
    def reset(cls):
        """Скидає єдиний екземпляр (для тестів)."""
        cls._instance = None


def demo():
    """Показує, що це один об'єкт."""
    AppConfig.reset()
    a, b = AppConfig(), AppConfig()
    a.set("theme", "dark")
    print(a is b, b.get("theme"), b.get("lang", "uk"))


if __name__ == "__main__":
    demo()
