#!/usr/bin/env python3
"""CLI calculator: sum/avg/max/min over numbers given as positional args.

Usage:
    python3 app.py [--op {sum,avg,max,min}] [--json] NUM [NUM ...]

Normal output prints just the result value. With --json, prints
{"op": <op>, "result": <value>}. With no numbers, prints 'no numbers'
to stderr and exits with code 2.
"""

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP


def compute(op, numbers):
    """Compute the result for `op` over `numbers` (list of floats).

    Uses Decimal (via str()) for sum/avg to avoid binary float error,
    quantized to 2 decimals with ROUND_HALF_UP.
    """
    if op == "max":
        return max(numbers)
    if op == "min":
        return min(numbers)

    total = sum((Decimal(str(p)) for p in numbers), Decimal("0"))
    if op == "sum":
        result = total
    elif op == "avg":
        result = total / Decimal(len(numbers))
    else:
        raise ValueError(f"unknown op: {op}")
    return float(result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compute sum/avg/max/min over numbers."
    )
    parser.add_argument("numbers", nargs="*", type=float, help="numbers to operate on")
    parser.add_argument(
        "--op",
        choices=["sum", "avg", "max", "min"],
        default="sum",
        help="operation to perform (default: sum)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="print result as JSON: {\"op\": <op>, \"result\": <value>}",
    )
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