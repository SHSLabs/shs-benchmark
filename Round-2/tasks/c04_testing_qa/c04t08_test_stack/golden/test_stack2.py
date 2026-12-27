import stack2
def test_stack():
    s=stack2.Stack(); s.push(1); s.push(2)
    assert s.peek()==2 and s.pop()==2 and s.pop()==1 and s.pop() is None
