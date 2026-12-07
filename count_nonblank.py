def count_nonblank(text: str) -> int:
    """Return the number of non-blank lines in *text*.

    Splits using ``str.splitlines()``, which handles ``\\n``, ``\\r\\n``,
    ``\\r`` and other Unicode line boundaries.  A line is blank when
    ``line.strip()`` is falsy (empty or whitespace-only).
    """
    return sum(1 for line in text.splitlines() if line.strip())
