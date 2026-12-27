class Account:
    def __init__(self): self._b=0
    def deposit(self,a): self._b+=a
    def balance(self): return self._b
