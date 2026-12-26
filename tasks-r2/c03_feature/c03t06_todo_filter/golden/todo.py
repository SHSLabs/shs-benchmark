class Todo:
    def __init__(self): self._i=[]
    def add(self,t): self._i.append([t,False])
    def items(self): return [t for t,_ in self._i]
    def complete(self,t):
        for it in self._i:
            if it[0]==t and not it[1]: it[1]=True; return True
        return False
    def pending(self): return [t for t,d in self._i if not d]
