"""Перевірки до задачі 12.9 (через assert)."""
import unittest

from ch12_grasp.rates import CachedRates, FixedRates, Money

RATES = {("USD", "UAH"): 40.0}


class TestRates(unittest.TestCase):
    """Перевірки Protected Variations."""

    def test_convert_same_code_with_any_provider(self):
        """Той самий клієнтський код працює з обома провайдерами."""
        usd = Money(10, "USD")
        for provider in (FixedRates(RATES), CachedRates(FixedRates(RATES))):
            assert usd.convert("UAH", provider) == Money(400.0, "UAH")

    def test_cache_counts_source_calls(self):
        """Повторні запити не звертаються до джерела."""
        cached = CachedRates(FixedRates(RATES))
        usd = Money(1, "USD")
        for _ in range(3):
            usd.convert("UAH", cached)
        assert cached.source_calls == 1

    def test_same_currency_and_unknown(self):
        """Та сама валюта — курс 1; невідома пара — ValueError."""
        assert Money(5, "UAH").convert("UAH", FixedRates({})).amount == 5
        try:
            Money(5, "EUR").convert("UAH", FixedRates({}))
        except ValueError:
            return
        raise AssertionError("очікувався ValueError")


if __name__ == "__main__":
    unittest.main()
