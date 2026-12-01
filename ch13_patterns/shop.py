"""Демонстрація міні-проєкту «Магазин» (задача 13.10)."""
from ch13_patterns.shop_cart import Cart
from ch13_patterns.shop_discounts import GiftWrap, PercentDiscount
from ch13_patterns.shop_history import AddCommand, History
from ch13_patterns.shop_products import ProductFactory


def demo():
    """Збирає всі патерни разом."""
    factory = ProductFactory()
    cart, history = Cart(), History()
    cart.subscribe(lambda event, p: print(f"[подія] {event}: {p.name}"))
    for kind, name, price in (("book", "Кобзар", 200),
                              ("electronics", "Планшет", 5000)):
        history.execute(AddCommand(cart, factory.create(kind, name, price)))
    wrapped = GiftWrap(PercentDiscount(10))
    print("Разом:", cart.total(), "|", cart.total(wrapped))
    history.undo()
    print("Після undo:", [p.name for p in cart.items()])


if __name__ == "__main__":
    demo()
