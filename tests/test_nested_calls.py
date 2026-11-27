from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_call_as_direct_argument_to_another_call():
    source = """clanker add(a, b) {
    ship a + b✨
}
clanker square(n) {
    ship n * n✨
}
hallucinate(square(add(2, 3)))✨"""
    assert run(source) == "25\n"
