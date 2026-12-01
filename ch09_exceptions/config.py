"""Задача 9.3: перетворення помилок із збереженням причини."""

MAX_PORT = 65535


class ConfigError(Exception):
    """Помилка конфігурації."""


def load_port(config):
    """Повертає порт із конфігурації або кидає ConfigError."""
    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("Не задано параметр port") from error
    except (ValueError, TypeError) as error:
        raise ConfigError("Порт має бути цілим числом") from error
    if not 1 <= port <= MAX_PORT:
        raise ConfigError(f"Порт {port} поза діапазоном 1..{MAX_PORT}")
    return port


def demo():
    """Показує причини помилок."""
    for config in ({}, {"port": "abc"}, {"port": "70000"}, {"port": "80"}):
        try:
            print(load_port(config))
        except ConfigError as error:
            print("ConfigError:", error, "| причина:",
                  type(error.__cause__).__name__)


if __name__ == "__main__":
    demo()
