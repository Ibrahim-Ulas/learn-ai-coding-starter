# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python 3.13+.

## Quick Start

```bash
uv run sloperator.py examples/fib.slop   # run a program
uv run pytest                            # tests
uv run ruff format --check               # formatting
uv run ruff check                        # linting
uv run ty check                          # type checking
uv run playground/server.py              # playground on :8080
```

From Windows, run these through WSL from the project root:
`wsl -e bash -lc 'cd /home/iboalp/learn-ai-coding-starter && <command>'`.

## Language

`.slop` files end every statement with `✨`; `hallucinate` joins its arguments with spaces:

```slop
slop count = 0✨
ralph count < 3 {
    hallucinate(count, “slop”)✨
    count = count + 1✨
}
```

The full specification — words, values, scoping, control flow, functions,
built-ins, operators, grammar, error behavior, and how to type the emoji — lives
in [docs/spec.md](docs/spec.md).

## Layout

| Path              | What it is                                |
| ----------------- | ----------------------------------------- |
| `sloperator.py`   | CLI entrypoint                            |
| `sloperator/`     | Lexer, parser, evaluator, and `runner.py` |
| `docs/spec.md`    | Language specification                    |
| `examples/`       | Example programs                          |
| `tests/`          | Pytest suite                              |
| `playground/`     | Web editor for running programs           |
