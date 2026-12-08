#!/usr/bin/env python3
"""Read UTF-8 text from stdin; print the character count of the longest
non-blank line (leading/trailing whitespace stripped, internal spaces kept).
Prints 0 for empty or all-whitespace input."""

import sys


def longest_line_length(text: str) -> int:
    """Return the max stripped-line length, or 0 if no non-blank line exists."""
    # Split on \n; this naturally handles CRLF because \r remains at the
    # end of each line fragment and is removed by strip().
    # str.splitlines() could also work but splits on more separators than
    # needed; split('\n') is explicit and predictable.
    lines = text.split('\n')
    max_len = 0
    for line in lines:
        stripped = line.strip()
        if len(stripped) > max_len:
            max_len = len(stripped)
    return max_len


def main() -> None:
    text = sys.stdin.read()
    print(longest_line_length(text))


if __name__ == '__main__':
    main()
