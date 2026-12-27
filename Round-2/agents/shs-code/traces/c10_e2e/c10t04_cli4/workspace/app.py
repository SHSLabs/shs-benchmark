#!/usr/bin/env python3
"""CLI that computes sum/avg/max/min over numbers given as positional args.

Usage:
    python3 app.py [--op {sum,avg,max,min}] [--json] NUM [NUM ...]

- Normal output: prints just the result value.
- With --json:   prints {"op": <op>, "result": <value>}
- With no numbers: prints 'no numbers' to stderr and exits with code 2.
"""

import argparse
import json
import sys


def parse_number(token):
    """Parse a numeric token; prefer int, fall back to float."""
    try:
        return int(token)
    except ValueError:
        pass
    try:
        value = float(token)
    except ValueError:
        raise ValueError(f"invalid number: {token!r}")
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError(f"invalid number: {token!r}")
    return value


def compute(op, numbers):
    if op == "sum":
        return sum(numbers)
    if op == "avg":
        return sum(numbers) / len(numbers)
    if op == "max":
        return max(numbers)
    if op == "min":
        return min(numbers)
    raise ValueError(f"unknown op: {op!r}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compute sum/avg/max/min over numbers."
    )
    parser.add_argument("numbers", nargs="*", metavar="NUM",
                        help="numbers to operate on")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"],
                        default="sum", help="operation (default: sum)")
    parser.add_argument("--json", action="store_true", dest="as_json",
                        help="print result as JSON")
    args = parser.parse_args(argv)

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        return 2

    try:
        numbers = [parse_number(tok) for tok in args.numbers]
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    result = compute(args.op, numbers)

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())