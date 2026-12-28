"""Command-line interface for single-argument inference."""

import argparse
import json
import sys
from importlib.metadata import version

from .engine import critical_thinking


def main() -> None:
    parser = argparse.ArgumentParser(prog="kaplo", description=__doc__)
    parser.add_argument("argument", nargs="?", help="read from stdin if omitted")
    parser.add_argument("--json", action="store_true", help="emit a JSON record")
    parser.add_argument("--version", action="version", version=version("kaplo-erectus"))
    args = parser.parse_args()
    if args.argument is None and sys.stdin.isatty():
        parser.error("provide an argument or pipe text via stdin")
    argument = sys.stdin.read() if args.argument is None else args.argument
    label = critical_thinking(argument)
    if args.json:
        print(json.dumps({"label": label, "code_points": len(argument)}, ensure_ascii=False))
    else:
        print(label)


if __name__ == "__main__":
    main()
