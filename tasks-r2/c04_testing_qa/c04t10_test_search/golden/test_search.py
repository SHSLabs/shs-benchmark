import search
def test_find(): assert search.find_first([5,6,7],6)==1 and search.find_first([5],9)==-1
def test_count(): assert search.count_occ([1,1,2],1)==2
