def _scaled(x):
    if not x > 0:
        return 0
    doubled = x * 2
    if doubled > 10:
        return doubled
    return doubled + 1


def process(data):
    return [_scaled(x) for x in data]