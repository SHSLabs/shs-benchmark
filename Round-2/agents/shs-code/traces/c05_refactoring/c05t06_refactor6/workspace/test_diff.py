import random
from messy import process

def old(data):
    result=[]
    for x in data:
        if x>0:
            y=x*7
            if y>10:
                result.append(y)
            else:
                result.append(y+1)
        else:
            result.append(0)
    return result

cases = [
    [], [0], [-1], [-100], [1], [10/7], [10/7 - 1e-9], [10/7 + 1e-9],
    [2, -3, 0, 1.5, 100], [0.0, -0.0], [1e-12], [-1e-12],
]
random.seed(42)
for _ in range(200):
    cases.append([random.uniform(-1000, 1000) for _ in range(random.randint(0, 20))])

for c in cases:
    assert old(c) == process(c), f"MISMATCH on {c}"
print(f"PASS: {len(cases)} cases (12 edge + 200 random), all identical")
