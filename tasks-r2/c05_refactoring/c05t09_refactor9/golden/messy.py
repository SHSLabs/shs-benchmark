def _transform(x):
    if x <= 0:
        return 0
    y = x * 10
    return y if y > 10 else y + 1


def process(data):
    return [_transform(x) for x in data]
