# Agent Notes

## Project layout

- `sloperator.py` — CLI entrypoint; delegates to `sloperator.runner`.
- `sloperator/` — interpreter package: `lexer/` (scanner, tokens), `parser/`
  (recursive descent parser, AST), `evaluator/` (interpreter, scopes, values),
  `errors.py`, and `runner.py`.
- `docs/spec.md` — the language specification.
- `examples/` — sample `.slop` programs.
- `tests/` — pytest suite, including parser/lexer regression tests.
- `playground/` — web editor for running programs.

## Validation

After any code change, run `uv run ruff format` to format the code. Then run
these from the project root before considering work done:

```bash
uv run pytest                           # full test suite
uv run pytest tests/test_comparisons.py # comparison/precedence regression tests
uv run ruff format --check              # formatting (fix: uv run ruff format)
uv run ruff check                       # linting (fix: uv run ruff check --fix)
uv run ty check                         # type checking
```

## Regression tests

Add a regression test whenever you fix a bug or change observable behaviour,
so the old failure or the new behaviour is locked in:

- Parser/AST changes: add a focused case to `tests/test_parser.py`, or a new
  test file when the concern is distinct (e.g. `tests/test_precedence.py`,
  `tests/test_nested_calls.py`).
- Lexer/diagnostic changes: cover exact stderr text and line numbers in
  `tests/test_lexer_regression.py`; changing a message means updating the
  tests that assert it.
- New or modified `examples/*.slop` files are executed by
  `tests/test_examples.py` and must exit 0 with empty stderr and non-empty
  stdout.

## Language behaviour

Do not infer SlopLang semantics from other languages. Precedence, scoping,
operators, error behaviour, and syntax are defined in
[docs/spec.md](docs/spec.md); read it before changing the lexer, parser, or
evaluator.
