def find_first(l,x):
    for i,v in enumerate(l):
        if v==x: return i
    return -1
def count_occ(l,x): return l.count(x)
