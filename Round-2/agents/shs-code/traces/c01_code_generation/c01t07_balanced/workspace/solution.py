"""Bracket balance checker.

Provides ``is_balanced(s)`` which returns True if the bracket characters
``()``, ``[]`` and ``{}`` in ``s`` are balanced and correctly nested.
All other characters are ignored. The empty string is balanced.
"""

_PAIRS = {")": "(", "]": "[", "}": "{"}
_OPENERS = frozenset(_PAIRS.values())
_CLOSERS = frozenset(_PAIRS)


def is_balanced(s):
    """Return True if brackets in ``s`` are balanced and correctly nested.

    Non-bracket characters are ignored. An empty (or bracket-free) string
    is considered balanced.
    """
    stack = []
    for ch in s:
        if ch in _OPENERS:
            stack.append(ch)
        elif ch in _CLOSERS:
            if not stack or stack.pop() != _PAIRS[ch]:
                return False
    return not stack