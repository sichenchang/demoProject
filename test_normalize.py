"""Tests for normalize_ws — at least 18 independent unittest methods."""

import unittest

from normalize import normalize_ws


class TestNormalizeWsBasic(unittest.TestCase):
    """Basic / happy-path tests."""

    def test_01_plain_ascii(self):
        """Plain ASCII string with no extra whitespace is returned as-is."""
        self.assertEqual(normalize_ws("hello world"), "hello world")

    def test_02_leading_trailing_spaces(self):
        """Leading and trailing ASCII spaces are stripped."""
        self.assertEqual(normalize_ws("  hello  "), "hello")

    def test_03_multiple_internal_spaces(self):
        """Runs of internal ASCII spaces collapse to one."""
        self.assertEqual(normalize_ws("a   b    c"), "a b c")

    def test_04_tabs(self):
        """Tabs are treated as whitespace and collapsed."""
        self.assertEqual(normalize_ws("a\t\tb"), "a b")

    def test_05_newlines(self):
        """Newlines (\\n, \\r) are whitespace."""
        self.assertEqual(normalize_ws("a\n\nb\rc"), "a b c")

    def test_06_mixed_whitespace(self):
        """Mixed tabs, spaces, and newlines collapse uniformly."""
        self.assertEqual(normalize_ws(" \t \n a \r\n b "), "a b")

    def test_07_empty_string(self):
        """Empty string returns empty string."""
        self.assertEqual(normalize_ws(""), "")

    def test_08_only_whitespace(self):
        """String of only whitespace returns empty string."""
        self.assertEqual(normalize_ws("   \t\n  "), "")

    def test_09_single_char(self):
        """Single non-whitespace character is unchanged."""
        self.assertEqual(normalize_ws("x"), "x")

    def test_10_leading_trailing_tabs(self):
        """Leading/trailing tabs are stripped."""
        self.assertEqual(normalize_ws("\thello\t"), "hello")


class TestNormalizeWsUnicode(unittest.TestCase):
    """Unicode-specific whitespace handling."""

    def test_11_no_break_space(self):
        """U+00A0 NO-BREAK SPACE is whitespace and collapsed."""
        self.assertEqual(normalize_ws("a  b"), "a b")

    def test_12_ideographic_space(self):
        """U+3000 IDEOGRAPHIC SPACE is whitespace."""
        self.assertEqual(normalize_ws("　hello　"), "hello")

    def test_13_em_space(self):
        """U+2003 EM SPACE is whitespace."""
        self.assertEqual(normalize_ws("a  b"), "a b")

    def test_14_thin_space(self):
        """U+2009 THIN SPACE is whitespace."""
        self.assertEqual(normalize_ws(" a b "), "a b")

    def test_15_leading_unicode_ws(self):
        """Leading Unicode whitespace (U+2002 EN SPACE) is stripped."""
        self.assertEqual(normalize_ws(" hello"), "hello")

    def test_16_trailing_unicode_ws(self):
        """Trailing Unicode whitespace is stripped."""
        self.assertEqual(normalize_ws("world "), "world")

    def test_17_mixed_ascii_and_unicode_ws(self):
        """ASCII + Unicode whitespace all collapse to single ASCII space."""
        self.assertEqual(normalize_ws("a  \t  b"), "a b")

    def test_18_cjk_text(self):
        """CJK characters are preserved; only surrounding ws is touched."""
        self.assertEqual(normalize_ws("  你好  世界  "), "你好 世界")


class TestNormalizeWsEdgeCases(unittest.TestCase):
    """Edge cases and type checking."""

    def test_19_none_raises_type_error(self):
        """Passing None raises TypeError."""
        with self.assertRaises(TypeError):
            normalize_ws(None)

    def test_20_int_raises_type_error(self):
        """Passing an int raises TypeError."""
        with self.assertRaises(TypeError):
            normalize_ws(42)

    def test_21_bytes_raises_type_error(self):
        """Passing bytes raises TypeError."""
        with self.assertRaises(TypeError):
            normalize_ws(b"hello")

    def test_22_list_raises_type_error(self):
        """Passing a list raises TypeError."""
        with self.assertRaises(TypeError):
            normalize_ws(["a", "b"])

    def test_23_already_normal(self):
        """Already-normalized string is returned unchanged."""
        self.assertEqual(normalize_ws("already normal"), "already normal")

    def test_24_internal_single_space_preserved(self):
        """A single internal space stays a single space."""
        self.assertEqual(normalize_ws("a b"), "a b")

    def test_25_form_feed_vertical_tab(self):
        """Form-feed (\\f) and vertical tab (\\v) are whitespace."""
        self.assertEqual(normalize_ws("a\f\vb"), "a b")


if __name__ == "__main__":
    unittest.main()
