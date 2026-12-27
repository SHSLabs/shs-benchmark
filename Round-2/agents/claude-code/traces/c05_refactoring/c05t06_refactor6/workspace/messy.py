def _scaled(x):
    if not x > 0:  # not `x <= 0`: NaN must fall through to 0, as before
        return 0
    y = x * 7
    return y if y > 10 else y + 1


def process(data):
    return [_scaled(x) for x in data]