"""Задача 9.5: транзакція як менеджер контексту."""
import copy


class Database:
    """Проста база: словник data."""

    def __init__(self, data=None):
        """Створює базу з початковими даними."""
        self.data = dict(data or {})


class Transaction:
    """При виняткові всередині with усі зміни відкочуються."""

    def __init__(self, db):
        """Створює транзакцію для бази db."""
        self._db = db
        self._snapshot = None

    def __enter__(self):
        """Робить знімок даних."""
        self._snapshot = copy.deepcopy(self._db.data)
        return self._db

    def __exit__(self, exc_type, exc, traceback):
        """Відкочує зміни при помилці; виняток не гасить."""
        if exc_type is not None:
            self._db.data.clear()
            self._db.data.update(self._snapshot)
        return False


def demo():
    """Показує відкіт і фіксацію."""
    db = Database({"a": 1})
    with Transaction(db):
        db.data["b"] = 2
    try:
        with Transaction(db):
            db.data["c"] = 3
            raise RuntimeError("збій")
    except RuntimeError:
        print(db.data)


if __name__ == "__main__":
    demo()
