#!/usr/bin/env python3
"""CLI that computes sum/avg/max/min over numbers given as positional args.

Usage:
    python3 app.py [--op {sum,avg,max,min}] [--json] 1 2 3

Normal output prints just the result value.
With --json prints {"op": <op>, "result": <value>}.
With no numbers: prints 'no numbers' to stderr and exits with code 2.
"""

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP


def compute(op, values):
    """Apply op to a list of Decimals; return a Decimal result."""
    if op == "sum":
        return sum(values, Decimal("0"))
    if op == "avg":
        return sum(values, Decimal("0")) / Decimal(len(values))
    if op == "max":
        return max(values)
    if op == "min":
        return min(values)
    raise ValueError(f"unknown op: {op}")


def to_number(value):
    """Convert a Decimal to int when integral, else a float (2-dp safe)."""
    d = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if d == d.to_integral_value():
        return int(d)
    return float(d)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compute sum/avg/max/min of numbers.")
    parser.add_argument("numbers", nargs="*", metavar="NUMBER",
                        help="numbers to operate on")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum",
                        help="operation to perform (default: sum)")
    parser.add_argument("--json", action="store_true", dest="as_json",
                        help="print result as JSON")
    args = parser.parse_args(argv)

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        return 2

    try:
        values = [Decimal(n) for n in args.numbers]
    except Exception:
        print("invalid number", file=sys.stderr)
        return 2

    result = to_number(compute(args.op, values))

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())