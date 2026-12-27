class Stack:
    def __init__(self): self._a=[]
    def push(self,x): self._a.append(x)
    def pop(self): return self._a.pop() if self._a else None
    def is_empty(self): return not self._a
