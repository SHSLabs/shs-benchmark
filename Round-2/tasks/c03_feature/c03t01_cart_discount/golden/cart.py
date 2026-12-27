class Cart:
    def __init__(self): self._items=[]; self._factor=1.0
    def add(self, price): self._items.append(price)
    def total(self): return round(sum(self._items)*self._factor,2)
    def apply_discount(self, percent):
        if not 0<=percent<=100: raise ValueError(percent)
        self._factor *= (1-percent/100)
