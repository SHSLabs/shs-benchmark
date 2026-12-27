class Todo:
    def __init__(self): self._i=[]  # list of [title, done]
    def add(self,t): self._i.append([t, False])
    def items(self): return [t for t,_ in self._i]
    def complete(self,t):
        for rec in self._i:
            if rec[0]==t and not rec[1]:
                rec[1]=True
                return True
        return False
    def pending(self): return [t for t,d in self._i if not d]
