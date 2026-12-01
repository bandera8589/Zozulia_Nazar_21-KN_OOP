"""Тести до задачі 13.10 (міні-проєкт «Магазин»)."""
import unittest

from ch13_patterns.shop_cart import Cart
from ch13_patterns.shop_discounts import (
    Discount, GiftWrap, NoDiscount, PercentDiscount)
from ch13_patterns.shop_history import AddCommand, History, RemoveCommand
from ch13_patterns.shop_products import ProductFactory


class TestFactory(unittest.TestCase):
    """Тести ProductFactory."""

    def test_vat_by_kind(self):
        """Різний ПДВ для книг і електроніки."""
        f = ProductFactory()
        self.assertEqual(f.create("book", "Кобзар", 100).price_with_vat(), 107)
        self.assertEqual(f.create("electronics", "ТВ", 100).price_with_vat(),
                         120)

    def test_unknown_and_invalid(self):
        """Невідомий вид і від'ємна ціна."""
        with self.assertRaises(ValueError):
            ProductFactory().create("food", "x", 1)
        with self.assertRaises(ValueError):
            ProductFactory().create("book", "x", -1)

    def test_register_new_kind(self):
        """Новий вид без змін фабрики."""
        f = ProductFactory()
        f.register("food", 0.0)
        self.assertEqual(f.create("food", "Хліб", 30).price_with_vat(), 30)


class TestCart(unittest.TestCase):
    """Тести Cart, знижок і історії."""

    def setUp(self):
        """Готує кошик і два товари."""
        f = ProductFactory()
        self.book = f.create("book", "Книга", 100)
        self.tv = f.create("electronics", "ТВ", 1000)
        self.cart = Cart()

    def test_listeners_get_events(self):
        """Слухачі отримують події зміни."""
        events = []
        self.cart.subscribe(lambda event, p: events.append((event, p.name)))
        self.cart.add(self.book)
        self.cart.remove(self.book)
        self.assertEqual(events, [("added", "Книга"), ("removed", "Книга")])

    def test_total_with_discounts_and_wrap(self):
        """Знижка (Strategy) і необов'язкове пакування (Decorator)."""
        self.cart.add(self.book)
        self.cart.add(self.tv)
        self.assertEqual(self.cart.total(), 1307)
        percent = PercentDiscount(10)
        self.assertEqual(self.cart.total(percent), 1176.3)
        self.assertEqual(self.cart.total(GiftWrap(percent)), 1196.3)
        self.assertEqual(Cart().total(NoDiscount()), 0)

    def test_extension_new_discount(self):
        """Нова знижка без змін Cart."""
        class Flat(Discount):
            """Мінус 100 грн."""

            def apply(self, amount):
                """Віднімає 100."""
                return amount - 100
        self.cart.add(self.tv)
        self.assertEqual(self.cart.total(Flat()), 1100)

    def test_history_undo(self):
        """undo скасовує додавання та видалення."""
        history = History()
        history.execute(AddCommand(self.cart, self.book))
        history.execute(AddCommand(self.cart, self.tv))
        history.execute(RemoveCommand(self.cart, self.book))
        self.assertEqual(self.cart.items(), (self.tv,))
        history.undo()
        self.assertEqual(set(self.cart.items()), {self.book, self.tv})
        history.undo()
        history.undo()
        self.assertEqual(self.cart.items(), ())
        self.assertFalse(history.undo())

    def test_remove_missing_and_invalid_discount(self):
        """Видалення відсутнього товару та некоректна знижка."""
        with self.assertRaises(ValueError):
            self.cart.remove(self.book)
        with self.assertRaises(ValueError):
            PercentDiscount(101)


if __name__ == "__main__":
    unittest.main()
