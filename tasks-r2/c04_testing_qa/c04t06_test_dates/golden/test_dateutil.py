import dateutil
def test_leap(): assert dateutil.is_leap(2024) and not dateutil.is_leap(2023) and not dateutil.is_leap(1900) and dateutil.is_leap(2000)
def test_feb(): assert dateutil.days_in_feb(2024)==29 and dateutil.days_in_feb(2023)==28
