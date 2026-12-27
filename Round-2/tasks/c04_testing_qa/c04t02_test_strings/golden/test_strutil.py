import strutil
def test_shout(): assert strutil.shout('hi')=='HI!'
def test_whisper(): assert strutil.whisper('HI')=='hi'
def test_repeat(): assert strutil.repeat('ab',3)=='ababab'
