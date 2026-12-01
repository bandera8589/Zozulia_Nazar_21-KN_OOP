"""Задача 9.10: помилки між шарами та пакетна обробка."""


class NotFoundError(Exception):
    """Запис не знайдено в репозиторії."""

    def __init__(self, id):
        """Зберігає id."""
        super().__init__(f"Запис {id} не знайдено")
        self.id = id


class UserNotFoundError(Exception):
    """Користувача не знайдено (помилка рівня сервісу)."""

    def __init__(self, user_id):
        """Зберігає id користувача."""
        super().__init__(f"Користувача {user_id} не знайдено")
        self.user_id = user_id


class BatchError(Exception):
    """Під час пакетної обробки були помилки."""

    def __init__(self, errors):
        """Зберігає пари (елемент, помилка)."""
        super().__init__(f"Помилок: {len(errors)}")
        self.errors = errors


class Repository:
    """Сховище записів за id."""

    def __init__(self, data):
        """Створює репозиторій зі словника."""
        self._data = dict(data)

    def get(self, id):
        """Повертає запис або кидає NotFoundError."""
        if id not in self._data:
            raise NotFoundError(id)
        return self._data[id]


class UserService:
    """Сервіс користувачів над репозиторієм."""

    def __init__(self, repo):
        """Приймає репозиторій."""
        self._repo = repo

    def get_user(self, user_id):
        """Повертає користувача; NotFoundError → UserNotFoundError."""
        try:
            return self._repo.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    """Обробляє всі елементи; у кінці кидає BatchError, якщо були помилки."""
    results, errors = [], []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append((item, error))
    if errors:
        raise BatchError(errors)
    return results


def demo():
    """Показує пакетну обробку з помилками."""
    service = UserService(Repository({1: "Іван", 2: "Олена"}))
    try:
        process_all([1, 5, 2, 7], service.get_user)
    except BatchError as error:
        print(error, [item for item, _ in error.errors])


if __name__ == "__main__":
    demo()
