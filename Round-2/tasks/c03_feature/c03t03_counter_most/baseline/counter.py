class Counter:
    def __init__(self): self._d={}
    def add(self,w): self._d[w]=self._d.get(w,0)+1
    def count(self,w): return self._d.get(w,0)
