---
name: create-test-program
description: Create a SlopLang example program and an exact-output test for a language feature
---

# Create Test Program

Given a language feature, add a runnable example and lock in its exact output.

## Steps

1. **Read the spec.** Read `docs/spec.md` and use it as the source of truth for
   the feature's syntax, semantics, and output. Do not infer SlopLang behaviour
   from other languages.

2. **Write the example.** Add `examples/<feature>.slop`, where `<feature>` is a
   short kebab-case name (for example `string-concat.slop`).
   - Keep it minimal and focused on the feature.
   - Follow the spec: smart quotes (`“` `”`), `✨` after statements, `—` for
     comments, and the correct loop/conditional syntax.
   - Print at least one line with `hallucinate(...)`; `tests/test_examples.py`
     requires every example to exit 0 with empty stderr and non-empty stdout.

3. **Capture the exact output.** Run the example and note its precise stdout:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   Include trailing newlines and spacing exactly as printed.

4. **Add the exact-output test.** Add a case to
   `tests/test_example_outputs.py` (create the file if it does not exist). The
   test must assert the full `stdout`, not a substring, and also assert empty
   stderr and exit code 0.

   ```python
   """Exact stdout for example programs."""

   from pathlib import Path

   import pytest

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   @pytest.mark.parametrize(
       ("example", "expected_stdout"),
       [
           ("<feature>.slop", "<exact expected output>\n"),
       ],
   )
   def test_example_output(example: str, expected_stdout: str):
       result = run_source((EXAMPLES / example).read_text(encoding="utf-8"))
       assert result.stderr == ""
       assert result.exit_code == 0
       assert result.stdout == expected_stdout
   ```

5. **Validate.** Run the `validate` skill checks from the project root:
   `uv run pytest`, `uv run ruff format --check`, `uv run ruff check`, and
   `uv run ty check`. Report failures before proposing fixes.
