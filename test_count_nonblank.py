import unittest
from count_nonblank import count_nonblank


class TestCountNonblank(unittest.TestCase):

    # --- Acceptance cases (T1–T12) ---

    def test_empty_string(self):
        self.assertEqual(count_nonblank(""), 0)

    def test_single_line_no_newline(self):
        self.assertEqual(count_nonblank("hello"), 1)

    def test_trailing_lf(self):
        self.assertEqual(count_nonblank("hello\n"), 1)

    def test_two_lines_lf(self):
        self.assertEqual(count_nonblank("hello\nworld"), 2)

    def test_blank_lines_mixed_with_content(self):
        self.assertEqual(count_nonblank("line1\n\nline3\n\n"), 2)

    def test_crlf_and_lf_mixed(self):
        self.assertEqual(count_nonblank("a\r\nb\nc"), 3)

    def test_all_whitespace_lines(self):
        self.assertEqual(count_nonblank("   \n\t\n  "), 0)

    def test_unicode_cjk(self):
        self.assertEqual(count_nonblank("你好\n世界"), 2)

    def test_leading_trailing_spaces(self):
        self.assertEqual(count_nonblank("  hello  "), 1)

    def test_cr_lf_crlf_mixed(self):
        self.assertEqual(count_nonblank("a\rb\nc\r\nd"), 4)

    def test_only_newlines(self):
        self.assertEqual(count_nonblank("\n\n\n"), 0)

    def test_spaces_tabs_blank_lines(self):
        self.assertEqual(count_nonblank(" \n \t \n"), 0)

    # --- Structural tests (S1–S2) ---

    def test_idempotent(self):
        text = "a\nb\n\nc"
        self.assertEqual(count_nonblank(text), count_nonblank(text))

    def test_no_exception_on_normal(self):
        try:
            count_nonblank("normal text")
        except Exception as exc:
            self.fail(f"count_nonblank raised unexpected exception: {exc}")


if __name__ == "__main__":
    unittest.main()
