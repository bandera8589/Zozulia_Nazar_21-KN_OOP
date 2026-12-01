"""Задача 10.5: генератори."""
from itertools import islice


def chunks(seq, n):
    """Ділить послідовність на шматки по n елементів."""
    if n <= 0:
        raise ValueError("n має бути додатним")
    for start in range(0, len(seq), n):
        yield seq[start:start + n]


def windows(seq, k):
    """Ковзні вікна довжини k."""
    if k <= 0:
        raise ValueError("k має бути додатним")
    for start in range(len(seq) - k + 1):
        yield seq[start:start + k]


def take(iterable, n):
    """Перші n елементів (працює й з нескінченними ітераторами)."""
    return list(islice(iterable, n))


def primes():
    """Нескінченна послідовність простих чисел."""
    found = []
    candidate = 2
    while True:
        if all(candidate % p for p in found if p * p <= candidate):
            found.append(candidate)
            yield candidate
        candidate += 1


def demo():
    """Показує генератори."""
    print(list(chunks([1, 2, 3, 4, 5], 2)), list(windows("abcd", 2)))
    print(take(primes(), 8))


if __name__ == "__main__":
    demo()
