def word_freq(text):
    import re; d={}
    for w in re.findall(r'[a-z0-9]+', text.lower()): d[w]=d.get(w,0)+1
    return d
