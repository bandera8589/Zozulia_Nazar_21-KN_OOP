"""Задача 10.3: кошик і default_factory."""
from dataclasses import dataclass, field


@dataclass
class Cart:
    """Кошик із власним списком позицій."""

    items: list = field(default_factory=list)

    def add(self, name, price, qty=1):
        """Додає позицію (назва, ціна, кількість)."""
        if price < 0 or qty <= 0:
            raise ValueError("Ціна ≥ 0, кількість > 0")
        self.items.append((name, price, qty))

    def total(self):
        """Загальна вартість."""
        return sum(price * qty for _, price, qty in self.items)


def demo():
    """Показує незалежність кошиків."""
    a, b = Cart(), Cart()
    a.add("хліб", 30, 2)
    print(a.total(), b.total(), a.items is b.items)


if __name__ == "__main__":
    demo()
