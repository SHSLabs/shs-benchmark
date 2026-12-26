def process(data):
    result=[]
    for x in data:
        if x>0:
            y=x*10
            if y>10:
                result.append(y)
            else:
                result.append(y+1)
        else:
            result.append(0)
    return result
