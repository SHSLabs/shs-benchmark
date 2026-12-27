def reverse(s): return s[::-1]
def is_palindrome(s):
    t=''.join(c.lower() for c in s if c.isalnum()); return t==t[::-1]
def count_vowels(s): return sum(1 for c in s.lower() if c in 'aeiou')
