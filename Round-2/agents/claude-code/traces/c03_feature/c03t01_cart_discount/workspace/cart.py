class Cart:
    def __init__(self): self._items=[]; self._discount=1.0
    def add(self, price): self._items.append(price)
    def apply_discount(self, percent):
        if not isinstance(percent,(int,float)) or isinstance(percent,bool) or not 0<=percent<=100:
            raise ValueError("percent must be a number between 0 and 100")
        self._discount *= 1-percent/100
    def total(self): return round(sum(self._items)*self._discount,2)
