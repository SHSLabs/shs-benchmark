import calc
def test_add(): assert calc.add(2,3)==5
def test_sub(): assert calc.sub(5,2)==3
def test_mul(): assert calc.mul(3,4)==12
def test_div(): assert calc.div(10,4)==2.5
def test_div_zero():
    try:
        calc.div(1,0); assert False
    except ZeroDivisionError: pass
