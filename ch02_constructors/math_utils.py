"""Задача 2.4: клас лише зі статичними методами."""


class MathUtils:
    """Набір математичних функцій; об'єкти створювати не потрібно."""

    @staticmethod
    def gcd(a, b):
        """Найбільший спільний дільник (алгоритм Евкліда)."""
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n):
        """Повертає True, якщо n — просте число."""
        if n < 2:
            return False
        divisor = 2
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 1
        return True

    @staticmethod
    def factorial(n):
        """Факторіал n (n ≥ 0)."""
        if n < 0:
            raise ValueError("Факторіал від'ємного числа не існує")
        result = 1
        for k in range(2, n + 1):
            result *= k
        return result

    @staticmethod
    def fibonacci(n):
        """n-те число Фібоначчі (F0 = 0, F1 = 1)."""
        if n < 0:
            raise ValueError("Індекс не може бути від'ємним")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a


def demo():
    """Викликає методи без створення об'єктів."""
    print(MathUtils.gcd(12, 18), MathUtils.is_prime(97))
    print(MathUtils.factorial(5), MathUtils.fibonacci(10))


if __name__ == "__main__":
    demo()
