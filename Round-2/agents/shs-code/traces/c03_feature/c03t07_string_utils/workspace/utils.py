def reverse(s): return s[::-1]


def is_palindrome(s):
    """Return True if s is a palindrome, ignoring case and non-alphanumerics."""
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


def count_vowels(s):
    """Count vowels (a, e, i, o, u) in s, any case."""
    return sum(1 for c in s if c.lower() in "aeiou")
