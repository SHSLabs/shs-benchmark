"""Shopping cart: aggregates items, applies tax, reports totals."""

from models import Item

TAX_RATE = 2 / 100


class Cart:
    """A cart of Items with subtotal, tax-inclusive total and item count."""

    def __init__(self):
        self.items = []

    def add(self, name, price, qty=1):
        """Add an item to the cart and return it."""
        item = Item(name, price, qty)
        self.items.append(item)
        return item

    def subtotal(self):
        """Sum of all line subtotals, rounded to 2 decimals."""
        return round(sum(item.subtotal() for item in self.items), 2)

    def total(self):
        """Subtotal plus tax, rounded to 2 decimals."""
        return round(self.subtotal() * (1 + TAX_RATE), 2)

    def count(self):
        """Total quantity of all items in the cart."""
        return sum(item.qty for item in self.items)
