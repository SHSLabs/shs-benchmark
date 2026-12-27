"""Shop app data model: a single purchasable item."""


class Item:
    """A shop item with a name, unit price, and quantity."""

    def __init__(self, name, price, qty=1):
        self.name = name
        self.price = price
        self.qty = qty

    def subtotal(self):
        """Price extended by quantity, rounded to 2 decimals."""
        return round(self.price * self.qty, 2)

    def __repr__(self):
        return f"Item(name={self.name!r}, price={self.price!r}, qty={self.qty!r})"
