def shape(m): return (len(m), len(m[0]) if m else 0)
def transpose(m):
    return [list(r) for r in zip(*m)] if m else []
