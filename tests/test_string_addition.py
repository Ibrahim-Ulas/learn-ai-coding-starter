import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“ab” + “cd”", "abcd"),
        ("“” + “slop”", "slop"),
        ("“slop” + “”", "slop"),
        ("“a” + “b” + “c”", "abc"),
        ("“line\\n” + “break”", "line\nbreak"),
    ],
)
def test_hallucinate_string_addition(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_hallucinate_string_and_number_addition_fails():
    result = run_source("hallucinate(“a” + 1)✨")
    assert result.exit_code == 1
    assert result.stderr.rstrip("\n") == (
        "SlopLang runtime error at line 1: operands of '+' must both be numbers or both "
        "be strings, got string and number"
    )
