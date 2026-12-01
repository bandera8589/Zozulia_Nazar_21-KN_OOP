"""Перевірки до задачі 12.4 (через assert)."""
import unittest

from ch12_grasp.shipping import Address, City, Customer, Shipping


class TestShipping(unittest.TestCase):
    """Перевірки Low Coupling."""

    def test_known_and_unknown_city(self):
        """Відомі міста й тариф за замовчуванням."""
        shipping = Shipping()
        assert shipping.cost(Customer(Address(City("Київ")))) == 50
        assert shipping.cost(Customer(Address(City("Львів")))) == 70
        assert shipping.cost(Customer(Address(City("Умань")))) == 100

    def test_works_with_any_object_having_city_name(self):
        """Shipping не потребує Address і City."""
        class Stub:
            """Об'єкт лише з city_name()."""

            def city_name(self):
                """Повертає фіксоване місто."""
                return "Київ"
        assert Shipping().cost(Stub()) == 50

    def test_delegation_chain(self):
        """Делегування від клієнта до міста."""
        customer = Customer(Address(City("Одеса")))
        assert customer.city_name() == "Одеса"


if __name__ == "__main__":
    unittest.main()
