class Account:
    def __init__(self): self._b=0
    def deposit(self,a): self._b+=a
    def balance(self): return self._b
    def withdraw(self,a):
        if a<=0 or a>self._b: raise ValueError("insufficient funds or invalid amount")
        self._b-=a
    def transfer(self,other,a):
        if a<=0 or a>self._b: raise ValueError("insufficient funds or invalid amount")
        self._b-=a
        other._b+=a
