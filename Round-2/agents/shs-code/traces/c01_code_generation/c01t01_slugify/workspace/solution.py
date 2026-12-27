"""URL slugify utility.

Provides a single function, :func:`slugify`, that converts arbitrary text
into a URL-friendly slug. Importing this module has no side effects.
"""

import re

_NON_ALNUM_RUN = re.compile(r"[^a-z0-9]+")


def slugify(text):
    """Convert ``text`` to a URL slug.

    The text is lowercased, then every run of non-alphanumeric characters
    is replaced with a single ``-``. Leading and trailing ``-`` are
    stripped. Empty or symbol-only input returns ``''``.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("  !!!  ")
    ''
    """
    lowered = str(text).lower()
    slug = _NON_ALNUM_RUN.sub("-", lowered)
    return slug.strip("-")