"""Shopping cart with tax."""

try:
    from models import Item
except ImportError:
    from .models import Item

TAX_RATE = 10 / 100


class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price, qty=1):
        item = Item(name, price, qty)
        self.items.append(item)
        return item

    def subtotal(self):
        return round(sum(item.subtotal() for item in self.items), 2)

    def total(self):
        return round(self.subtotal() * (1 + TAX_RATE), 2)

    def count(self):
        return sum(item.qty for item in self.items)

    def __len__(self):
        return len(self.items)