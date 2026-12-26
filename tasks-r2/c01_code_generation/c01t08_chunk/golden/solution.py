def chunk(lst, size):
    if size<1: raise ValueError(size)
    return [lst[i:i+size] for i in range(0,len(lst),size)]
