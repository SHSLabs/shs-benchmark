def with_tax(price, rate=0.1): return round(price*(1+rate),2)
def discount(price, pct): return round(price*(1-pct/100),2)
