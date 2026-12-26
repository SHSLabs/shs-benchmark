def rle_encode(s):
    if not s: return ''
    out=[]; run=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]: run+=1
        else: out.append(s[i-1]+str(run)); run=1
    out.append(s[-1]+str(run)); return ''.join(out)
