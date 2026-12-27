def add_item(x, lst=None):
    result = list(lst) if lst is not None else []
    result.append(x)
    return result
