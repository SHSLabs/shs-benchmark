def caesar(text, shift):
    out=''
    for c in text:
        if 'a'<=c<='z': out+=chr((ord(c)-97+shift)%26+97)
        elif 'A'<=c<='Z': out+=chr((ord(c)-65+shift)%26+65)
        else: out+=c
    return out
