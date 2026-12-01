"""Задача 13.10: «Магазин» — товари (патерн Factory)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Незмінний товар зі ставкою ПДВ."""

    name: str
    price: float
    vat_rate: float

    def price_with_vat(self):
        """Ціна з ПДВ."""
        return round(self.price * (1 + self.vat_rate), 2)


class ProductFactory:
    """Factory: створює товари з різним ПДВ; нові види додаються
    через register() без зміни фабрики."""

    def __init__(self):
        """Створює фабрику з видами «книга» й «електроніка»."""
        self._vat = {"book": 0.07, "electronics": 0.20}

    def register(self, kind, vat_rate):
        """Реєструє новий вид товару зі ставкою ПДВ."""
        self._vat[kind] = vat_rate

    def create(self, kind, name, price):
        """Створює товар; невідомий вид або від'ємна ціна — ValueError."""
        if kind not in self._vat:
            raise ValueError(f"Невідомий вид товару: {kind}")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        return Product(name, price, self._vat[kind])
