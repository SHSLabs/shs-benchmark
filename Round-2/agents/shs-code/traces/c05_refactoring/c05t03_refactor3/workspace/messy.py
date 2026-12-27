def _scaled(x):
    if x <= 0:
        return 0
    y = x * 4
    return y if y > 10 else y + 1


def process(data):
    return [_scaled(x) for x in data]
