class Item:
    def __init__(self, name, price, qty=1):
        self.name = name
        self.price = price
        self.qty = qty

    def subtotal(self):
        return round(self.price * self.qty, 2)

    def __repr__(self):
        return f"Item({self.name!r}, {self.price!r}, qty={self.qty!r})"