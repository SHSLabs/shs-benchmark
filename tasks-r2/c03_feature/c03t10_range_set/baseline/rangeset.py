class RangeSet:
    def __init__(self): self._r=[]
    def add(self,lo,hi): self._r.append((lo,hi))
    def contains(self,x): return any(lo<=x<=hi for lo,hi in self._r)
