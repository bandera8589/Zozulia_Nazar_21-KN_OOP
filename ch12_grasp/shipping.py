"""Задача 12.4: Low Coupling."""

CITY_COST = {"Київ": 50, "Львів": 70}
DEFAULT_COST = 100


class City:
    """Місто."""

    def __init__(self, name):
        """Створює місто."""
        self.name = name


class Address:
    """Адреса: знає лише своє місто."""

    def __init__(self, city):
        """Створює адресу."""
        self._city = city

    def city_name(self):
        """Назва міста (делегат)."""
        return self._city.name


class Customer:
    """Клієнт: знає лише свою адресу."""

    def __init__(self, address):
        """Створює клієнта."""
        self._address = address

    def city_name(self):
        """Назва міста клієнта (делегат через адресу)."""
        return self._address.city_name()


class Shipping:
    """GRASP — Low Coupling: залежить лише від методу city_name(),
    тому не знає ні про Address, ні про City і працює з будь-яким
    об'єктом, що має такий метод."""

    def cost(self, customer):
        """Вартість доставки за містом."""
        return CITY_COST.get(customer.city_name(), DEFAULT_COST)


def demo():
    """Показує вартість доставки."""
    customer = Customer(Address(City("Львів")))
    print(Shipping().cost(customer))


if __name__ == "__main__":
    demo()
