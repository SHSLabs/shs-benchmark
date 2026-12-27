import random
from messy import process


def old(data):
    result=[]
    for x in data:
        if x>0:
            y=x*4
            if y>10:
                result.append(y)
            else:
                result.append(y+1)
        else:
            result.append(0)
    return result


cases = [
    [],                 # empty
    [0],                # zero boundary
    [-1, -100, -0.5],   # negatives
    [1, 2, 3],          # y<=10 branch (4,8,12 -> 12>10)
    [2.5, 2.6],         # y exactly 10 boundary (10 -> 11; 10.4 -> 10.4)
    [0.0001, 1e9],      # tiny positive, huge
    [True, False],      # bools behave as ints
]

random.seed(42)
for _ in range(200):
    cases.append([random.uniform(-1000, 1000) for _ in range(random.randint(0, 10))])

for i, c in enumerate(cases):
    o, n = old(c), process(c)
    assert o == n, f"case {i}: {c!r} -> old={o!r} new={n!r}"

print(f"PASS: {len(cases)} cases, old == new for all")
