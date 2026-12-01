"""Задача 9.2: помилки валідації з іменем поля."""

MAX_AGE = 150


class ValidationError(Exception):
    """Помилка валідації поля."""

    def __init__(self, field, message):
        """Зберігає поле й повідомлення."""
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message


def _check_name(data):
    """Перевіряє ім'я; повертає помилку або None."""
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return ValidationError("name", "не може бути порожнім")
    return None


def _check_age(data):
    """Перевіряє вік; повертає помилку або None."""
    age = data.get("age")
    if not isinstance(age, int) or not 0 <= age <= MAX_AGE:
        return ValidationError("age", "має бути цілим від 0 до 150")
    return None


def _check_email(data):
    """Перевіряє email; повертає помилку або None."""
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        return ValidationError("email", "має містити @")
    return None


CHECKS = (_check_name, _check_age, _check_email)


def collect_errors(data):
    """Повертає список усіх помилок валідації."""
    results = (check(data) for check in CHECKS)
    return [error for error in results if error is not None]


def validate_user(data):
    """Кидає помилку на першому проблемному полі."""
    errors = collect_errors(data)
    if errors:
        raise errors[0]


def demo():
    """Показує першу та всі помилки."""
    bad = {"name": "", "age": 200, "email": "x"}
    print([str(e) for e in collect_errors(bad)])
    try:
        validate_user(bad)
    except ValidationError as error:
        print("Перша:", error.field)


if __name__ == "__main__":
    demo()
