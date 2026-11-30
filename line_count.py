"""Non-empty line counter using Python standard library only."""

import sys


def count_nonempty_lines(text: str) -> int:
    """Return the number of lines in *text* that are non-empty after stripping.

    Uses ``str.splitlines()`` to split, which correctly handles ``\\n``,
    ``\\r\\n``, ``\\r`` and other Unicode line boundaries.  A line counts as
    non-empty when ``line.strip()`` is truthy.
    """
    return sum(1 for line in text.splitlines() if line.strip())


if __name__ == "__main__":
    data = sys.stdin.read()
    print(count_nonempty_lines(data))
