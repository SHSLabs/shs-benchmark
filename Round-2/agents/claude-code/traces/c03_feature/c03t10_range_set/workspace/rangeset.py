class RangeSet:
    def __init__(self): self._r=[]

    def add(self,lo,hi):
        if lo>hi: lo,hi=hi,lo
        self._r.append((lo,hi))
        self._r.sort()
        merged=[]
        for lo,hi in self._r:
            if merged and lo<=merged[-1][1]+1:
                p=merged[-1]
                merged[-1]=(p[0],max(p[1],hi))
            else:
                merged.append((lo,hi))
        self._r=merged

    def contains(self,x): return any(lo<=x<=hi for lo,hi in self._r)

    def size(self): return sum(hi-lo+1 for lo,hi in self._r)

    def ranges(self): return list(self._r)