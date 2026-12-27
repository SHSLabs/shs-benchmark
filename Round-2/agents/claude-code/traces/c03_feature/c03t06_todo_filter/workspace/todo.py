class Todo:
    def __init__(self): self._i=[]; self._done=set()
    def add(self,t): self._i.append(t); return t
    def items(self): return list(self._i)
    def complete(self,t):
        for i,x in enumerate(self._i):
            if x==t and i not in self._done: self._done.add(i); return True
        return False
    def pending(self): return [x for i,x in enumerate(self._i) if i not in self._done]