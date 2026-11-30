"""Unicode whitespace normalization utility."""

import re
import unicodedata


def normalize_ws(text):
    """Normalize whitespace in *text*.

    * Strip leading and trailing Unicode whitespace.
    * Collapse every run of consecutive Unicode whitespace characters
      into a single ASCII space (U+0020).
    * Raise ``TypeError`` when *text* is not a ``str``.

    Unicode whitespace is any codepoint whose general category is Zs
    (Space_Separator) or whose bidirectional class is WS, plus the
    standard control characters \\t, \\n, \\r, \\f, \\v.
    """
    if not isinstance(text, str):
        raise TypeError(
            f"normalize_ws() argument must be str, not {type(text).__name__}"
        )

    # Build a set of Unicode whitespace codepoints for the regex.
    # \\s in Python re with UNICODE flag already covers [ \\t\\n\\r\\f\\v]
    # plus every Zs / Zl / Zp character, which is exactly what we want.
    _WS_RE = re.compile(r"\s+", re.UNICODE)

    return _WS_RE.sub(" ", text).strip()
