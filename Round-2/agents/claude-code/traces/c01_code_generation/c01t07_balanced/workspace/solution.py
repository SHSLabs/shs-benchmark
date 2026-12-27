"""Bracket balance check."""

_PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s):
    """Return True if the brackets ()[]{} in s are balanced and correctly nested."""
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in _PAIRS:
            if not stack or stack.pop() != _PAIRS[ch]:
                return False
    return not stack