from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_loop_with_false_condition_prints_nothing():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}
"""
    assert run(source) == ""
