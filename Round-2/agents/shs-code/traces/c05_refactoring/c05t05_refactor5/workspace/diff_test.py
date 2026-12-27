import random
from messy import process


def old(data):
    result=[]
    for x in data:
        if x>0:
            y=x*6
            if y>10:
                result.append(y)
            else:
                result.append(y+1)
        else:
            result.append(0)
    return result


cases = [
    [],
    [0],
    [-1, -5, 0],
    [1, 2, 3],
    [1.6, 1.7, 5/3, 10/6],          # boundary around y == 10
    [10/6 + 1e-12, 10/6 - 1e-12],
    [0.0001, 1e9, -1e9],
    [float('inf'), float('-inf')],
]

random.seed(42)
for _ in range(200):
    cases.append([random.uniform(-100, 100) for _ in range(random.randint(0, 20))])

for i, c in enumerate(cases):
    assert old(c) == process(c), f"MISMATCH case {i}: {c}"

print(f"PASS: {len(cases)} cases, all identical")