import listutil
def test_head(): assert listutil.head([1,2])==1 and listutil.head([]) is None
def test_tail(): assert listutil.tail([1,2,3])==[2,3]
def test_total(): assert listutil.total([1,2,3])==6
