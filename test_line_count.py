"""Tests for line_count.count_nonempty_lines."""

import subprocess
import sys
import unittest

from line_count import count_nonempty_lines


class TestCountNonemptyLines(unittest.TestCase):
    """Unit tests covering the requirements from the workitem."""

    # --- Empty input ---
    def test_empty_string(self):
        """Empty input returns 0."""
        self.assertEqual(count_nonempty_lines(""), 0)

    # --- Blank / whitespace-only lines ---
    def test_only_blank_lines(self):
        """Lines that are purely whitespace do not count."""
        self.assertEqual(count_nonempty_lines("   \n\n  \t  \n"), 0)

    def test_blank_lines_mixed(self):
        """Blank lines interspersed with content are skipped."""
        text = "hello\n\n  \nworld\n"
        self.assertEqual(count_nonempty_lines(text), 2)

    # --- CRLF line endings ---
    def test_crlf(self):
        """Windows-style CRLF endings are handled correctly."""
        text = "apple\r\n\r\nbanana\r\n"
        self.assertEqual(count_nonempty_lines(text), 2)

    # --- Chinese characters ---
    def test_chinese(self):
        """Non-ASCII (Chinese) content counts normally."""
        text = "苹果\n\n香蕉\n"
        self.assertEqual(count_nonempty_lines(text), 2)

    # --- Last line without trailing newline ---
    def test_no_trailing_newline(self):
        """A final line without a trailing newline still counts."""
        text = "apple\n\nbanana"
        self.assertEqual(count_nonempty_lines(text), 2)

    # --- Workitem example ---
    def test_workitem_example(self):
        """The workitem example: 苹果, blank line, 香蕉 → 2."""
        text = "苹果\n\n香蕉\n"
        self.assertEqual(count_nonempty_lines(text), 2)

    # --- CLI / stdin ---
    def test_cli_stdin(self):
        """Running as a script reads stdin and prints the integer result."""
        text = "苹果\n\n香蕉\n"
        result = subprocess.run(
            [sys.executable, "line_count.py"],
            input=text,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "2")


if __name__ == "__main__":
    unittest.main()
