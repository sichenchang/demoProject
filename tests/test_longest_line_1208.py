#!/usr/bin/env python3
"""Unit tests for tools/longest_line_1208.py — covers all 13 requirement examples."""

import io
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

# Allow importing from tools/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from longest_line_1208 import longest_line_length, main


class TestLongestLineLength(unittest.TestCase):
    """Direct function-level tests mapping to the 13 requirement examples."""

    def test_01_empty_input(self):
        self.assertEqual(longest_line_length(""), 0)

    def test_02_only_whitespace(self):
        self.assertEqual(longest_line_length("   \n  \n    \n"), 0)

    def test_03_basic_ascii_internal_space(self):
        self.assertEqual(longest_line_length("hello world\n"), 11)

    def test_04_leading_trailing_stripped(self):
        self.assertEqual(longest_line_length("  hello  \n"), 5)

    def test_05_internal_spaces_counted(self):
        self.assertEqual(longest_line_length("  a  b  c  \n"), 7)

    def test_06_multiline_max(self):
        self.assertEqual(longest_line_length("short\nthis is longer\nmid\n"), 14)

    def test_07_chinese_utf8(self):
        self.assertEqual(longest_line_length("你好世界\n"), 4)

    def test_08_chinese_english_mixed(self):
        self.assertEqual(longest_line_length("  你好 世界 hello  \n"), 11)

    def test_09_crlf(self):
        self.assertEqual(longest_line_length("hello\r\nworld\r\n"), 5)

    def test_10_crlf_with_whitespace(self):
        self.assertEqual(longest_line_length("  abc  \r\n  defgh  \r\n"), 5)

    def test_11_no_trailing_newline(self):
        self.assertEqual(longest_line_length("hello\nworld"), 5)

    def test_12_no_trailing_newline_longest_last(self):
        self.assertEqual(longest_line_length("ab\nlonger line here"), 16)

    def test_13_chinese_crlf_no_trailing(self):
        self.assertEqual(longest_line_length("短\r\n  这是最长的行  \r\nok"), 6)


class TestMainCLI(unittest.TestCase):
    """End-to-end CLI tests: pipe stdin → capture stdout."""

    def _run(self, input_text: str) -> str:
        with patch('sys.stdin', io.StringIO(input_text)):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                main()
            return captured.getvalue().strip()

    def test_cli_empty(self):
        self.assertEqual(self._run(""), "0")

    def test_cli_multiline(self):
        self.assertEqual(self._run("short\nthis is longer\nmid\n"), "14")

    def test_cli_chinese(self):
        self.assertEqual(self._run("你好世界\n"), "4")

    def test_cli_crlf(self):
        self.assertEqual(self._run("hello\r\nworld\r\n"), "5")

    def test_cli_no_trailing_newline(self):
        self.assertEqual(self._run("ab\nlonger line here"), "16")


if __name__ == '__main__':
    unittest.main()
