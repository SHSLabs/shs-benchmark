from itertools import groupby


def rle_encode(s):
    return ''.join(f'{char}{sum(1 for _ in group)}' for char, group in groupby(s))