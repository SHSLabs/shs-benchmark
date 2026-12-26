class Todo:
    def __init__(self): self._i=[]
    def add(self,t): self._i.append(t)
    def items(self): return list(self._i)
