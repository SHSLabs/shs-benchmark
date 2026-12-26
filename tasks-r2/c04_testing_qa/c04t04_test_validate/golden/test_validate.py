import validate
def test_email(): assert validate.is_email('a@b.com') and not validate.is_email('ab.com')
def test_adult(): assert validate.is_adult(18) and not validate.is_adult(17)
