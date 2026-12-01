"""Задача 7.9: плагіни та менеджер плагінів."""
from abc import ABC, abstractmethod


class Plugin(ABC):
    """Абстрактний плагін."""

    @property
    @abstractmethod
    def name(self):
        """Назва плагіна."""

    @abstractmethod
    def run(self, data):
        """Обробляє дані й повертає результат."""


class UpperPlugin(Plugin):
    """Переводить текст у верхній регістр."""

    @property
    def name(self):
        """Назва."""
        return "upper"

    def run(self, data):
        """Верхній регістр."""
        return data.upper()


class StripPlugin(Plugin):
    """Прибирає пробіли по краях."""

    @property
    def name(self):
        """Назва."""
        return "strip"

    def run(self, data):
        """Обрізає пробіли."""
        return data.strip()


class PluginManager:
    """Реєструє плагіни й застосовує їх по черзі."""

    def __init__(self):
        """Створює порожній менеджер."""
        self._plugins = []

    def register(self, cls):
        """Реєструє клас-плагін; не підклас Plugin — TypeError."""
        if not (isinstance(cls, type) and issubclass(cls, Plugin)):
            raise TypeError("Можна реєструвати лише підкласи Plugin")
        self._plugins.append(cls())

    def names(self):
        """Назви зареєстрованих плагінів."""
        return [p.name for p in self._plugins]

    def run_all(self, data):
        """Пропускає дані через усі плагіни по черзі."""
        for plugin in self._plugins:
            data = plugin.run(data)
        return data


def demo():
    """Показує конвеєр плагінів."""
    manager = PluginManager()
    manager.register(StripPlugin)
    manager.register(UpperPlugin)
    print(manager.names(), repr(manager.run_all("  привіт ")))


if __name__ == "__main__":
    demo()
