class RangeSet:
    def __init__(self): self._s=set()
    def add(self,lo,hi): self._s.update(range(lo,hi+1))
    def contains(self,x): return x in self._s
    def size(self): return len(self._s)
