#!/usr/bin/env python3
"""Count non-blank lines in a UTF-8 text file."""
import sys


def count_nonblank(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>", file=sys.stderr)
        return 2
    try:
        print(count_nonblank(sys.argv[1]))
        return 0
    except FileNotFoundError:
        print(f"Error: file not found: {sys.argv[1]}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
