class Counter:
    def __init__(self): self._d={}
    def add(self,w): self._d[w]=self._d.get(w,0)+1
    def count(self,w): return self._d.get(w,0)
    def most_common(self,n):
        if n<=0: return []
        items=sorted(self._d.items(),key=lambda kv:(-kv[1],kv[0]))
        return items[:n]
