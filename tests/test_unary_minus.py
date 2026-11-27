import pytest

from sloperator.runner import run_source


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


# Regression: booleans are ints in Python, so `-✅` could be silently evaluated
# as -1 unless unary minus explicitly excludes them.
@pytest.mark.parametrize("operand", ["✅", "❌"])
def test_unary_minus_rejects_booleans(operand: str):
    assert fails(f"hallucinate(-{operand})✨") == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean"
    )
