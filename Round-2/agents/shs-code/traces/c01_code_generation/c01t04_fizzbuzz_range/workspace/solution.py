"""FizzBuzz range solution.

Provides fizzbuzz(n): returns a list of strings for 1..n where multiples
of 3 become 'Fizz', multiples of 5 become 'Buzz', multiples of both become
'FizzBuzz', and all other numbers are their string representation.
n < 1 returns an empty list.
"""


def fizzbuzz(n):
    """Return the FizzBuzz sequence for 1..n as a list of strings."""
    if n < 1:
        return []
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result