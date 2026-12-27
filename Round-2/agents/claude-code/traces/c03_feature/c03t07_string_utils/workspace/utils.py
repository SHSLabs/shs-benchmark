def reverse(s): return s[::-1]


def is_palindrome(s):
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def count_vowels(s):
    return sum(1 for c in s if c.lower() in "aeiou")
