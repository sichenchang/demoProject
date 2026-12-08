"""Tests for count_nonblank.py — 12 cases covering the full matrix."""
import os
import subprocess
import sys

import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "count_nonblank.py")


def run_tool(*args, tmp_path=None):
    """Run count_nonblank.py via subprocess and return CompletedProcess."""
    cmd = [sys.executable, SCRIPT] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True)


# ---------------------------------------------------------------------------
# Happy-path cases (stdout == expected count, returncode == 0)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "name,content,expected",
    [
        ("empty_file",          "",                                    0),
        ("only_whitespace",     "   \n\t\n\n",                         0),
        ("chinese_text",        "你好世界\n这是一行中文\n\n",             2),
        ("crlf_endings",        "line1\r\nline2\r\n\r\n",               2),
        ("no_trailing_newline", "line1\nline2",                         2),
        ("mixed_content",       "hello\n   \n世界\n\n\t\nfinal",         3),
        ("single_blank_line",  "\n",                                   0),
        ("single_nonblank",    "x",                                    1),
        ("crlf_no_trailing",   "a\r\nb",                               2),
        ("fullwidth_space",    "　\n",                              0),
    ],
)
def test_count(tmp_path, name, content, expected):
    p = tmp_path / f"{name}.txt"
    p.write_text(content, encoding="utf-8")
    result = run_tool(str(p))
    assert result.returncode == 0, f"stderr: {result.stderr}"
    assert result.stdout.strip() == str(expected), (
        f"{name}: expected {expected}, got {result.stdout.strip()!r}"
    )


# ---------------------------------------------------------------------------
# Error-path cases
# ---------------------------------------------------------------------------

def test_file_not_found():
    result = run_tool("/nonexistent/path/does_not_exist.txt")
    assert result.returncode == 1
    assert result.stderr  # some error message on stderr


def test_no_args():
    result = run_tool()  # no file argument
    assert result.returncode == 2
    assert "Usage" in result.stderr or "usage" in result.stderr.lower()
