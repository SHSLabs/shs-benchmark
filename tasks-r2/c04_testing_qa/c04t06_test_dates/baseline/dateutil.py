def is_leap(y): return y%4==0 and (y%100!=0 or y%400==0)
def days_in_feb(y): return 29 if is_leap(y) else 28
