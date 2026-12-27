import random
from messy import process


def old(data):
    result = []
    for x in data:
        if x > 0:
            y = x * 9
            if y > 10:
                result.append(y)
            else:
                result.append(y + 1)
        else:
            result.append(0)
    return result


cases = [
    [],
    [0],
    [-1, -5, 0],
    [1, 2, 3],          # y=9 -> 10; y=18 -> 18; y=27 -> 27
    [1.2, 1.111, 1.112],  # boundary around y=10
    [0.0, -0.0],
    [10**6, -10**6],
]

random.seed(42)
for _ in range(200):
    cases.append([random.uniform(-100, 100) for _ in range(random.randint(0, 20))])

for i, c in enumerate(cases):
    assert old(c) == process(c), f"MISMATCH on case {i}: {c}"

print(f"PASS: {len(cases)} cases, old == new for all")
