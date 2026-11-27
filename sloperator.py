import argparse
import sys
from pathlib import Path

from sloperator.runner import check_program, run_program


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="uv run sloperator.py",
        description="Run or check SlopLang programs.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="check syntax without executing",
    )
    parser.add_argument("path", type=Path, help="path to .slop file")
    return parser


def main(argv: list[str]) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit as error:
        return error.code if isinstance(error.code, int) else 2

    path = args.path
    try:
        source = path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"could not read '{path}': {error.strerror}", file=sys.stderr)
        return 2

    if args.check:
        error = check_program(source)
    else:
        error = run_program(source, sys.stdout)

    if error is not None:
        sys.stdout.flush()
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
