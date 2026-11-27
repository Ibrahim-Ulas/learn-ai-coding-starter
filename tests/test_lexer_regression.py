import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


def test_escape_followed_by_raw_newline_reports_unknown_escape():
    # Regression: an escape sequence whose next character is a raw newline
    # ("“a\" + newline + "”") is rejected as an unknown escape. The diagnostic
    # currently embeds that newline verbatim rather than escaping it.
    source = "“a\\" + "\n" + "”"

    with pytest.raises(LexicalError) as info:
        tokenize(source)

    message = "unknown escape sequence '\\\n'"
    assert info.value.line == 1
    assert info.value.message == message
    assert str(info.value) == f"SlopLang lexical error at line 1: {message}"
