import pytest

from sloperator.runner import run_source


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


def test_unary_not_negates_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")
    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_unary_not_binds_tighter_than_equality():
    result = run_source("hallucinate(!✅ == ❌)✨")
    assert result.stdout == "✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("expression", "type_name"),
    [("1", "number"), ("“slop”", "string"), ("hallucinate", "clanker")],
)
def test_unary_not_rejects_non_booleans(expression: str, type_name: str):
    assert fails(f"hallucinate(!{expression})✨") == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, got {type_name}"
    )
