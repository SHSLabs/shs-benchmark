#!/usr/bin/env python3
"""CLI that computes sum/avg/max/min over numbers given as positional args."""

import argparse
import json
import sys


def compute(op, numbers):
    if op == "sum":
        return sum(numbers)
    if op == "avg":
        return sum(numbers) / len(numbers)
    if op == "max":
        return max(numbers)
    if op == "min":
        return min(numbers)
    raise ValueError(f"unknown op: {op}")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compute an operation over numbers.")
    parser.add_argument("numbers", nargs="*", type=float, help="numbers to operate on")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum",
                        help="operation to perform (default: sum)")
    parser.add_argument("--json", action="store_true", dest="as_json",
                        help="print result as JSON")
    args = parser.parse_args(argv)

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        return 2

    result = compute(args.op, args.numbers)

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())