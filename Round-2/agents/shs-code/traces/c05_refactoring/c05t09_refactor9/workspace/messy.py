def _scaled(x):
    y = x * 10
    return y if y > 10 else y + 1


def process(data):
    return [_scaled(x) if x > 0 else 0 for x in data]
