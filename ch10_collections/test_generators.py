"""Тести до задачі 10.5."""
import inspect
import unittest

from ch10_collections.generators import chunks, primes, take, windows


class TestGenerators(unittest.TestCase):
    """Тести генераторів."""

    def test_chunks(self):
        """Шматки, зокрема неповний останній і порожній вхід."""
        self.assertEqual(list(chunks([1, 2, 3, 4, 5], 2)),
                         [[1, 2], [3, 4], [5]])
        self.assertEqual(list(chunks([], 3)), [])

    def test_windows(self):
        """Ковзні вікна; вікно більше за послідовність — нічого."""
        self.assertEqual(list(windows("abcd", 2)), ["ab", "bc", "cd"])
        self.assertEqual(list(windows("ab", 5)), [])

    def test_take_and_primes(self):
        """take() із нескінченного генератора."""
        self.assertEqual(take(primes(), 8), [2, 3, 5, 7, 11, 13, 17, 19])
        self.assertEqual(take([1, 2], 5), [1, 2])

    def test_laziness(self):
        """Генератор нічого не рахує, поки його не обійдуть."""
        class Spy(list):
            """Список, що рахує звернення за елементами."""

            reads = 0

            def __getitem__(self, key):
                """Рахує звернення й повертає значення."""
                self.reads += 1
                return super().__getitem__(key)
        spy = Spy([1, 2, 3, 4])
        gen = chunks(spy, 2)
        self.assertTrue(inspect.isgenerator(gen))
        self.assertEqual(spy.reads, 0)
        next(gen)
        self.assertEqual(spy.reads, 1)

    def test_invalid(self):
        """Некоректні розміри (помилка при першому обході)."""
        with self.assertRaises(ValueError):
            list(chunks([1], 0))
        with self.assertRaises(ValueError):
            list(windows([1], 0))


if __name__ == "__main__":
    unittest.main()
