#!/usr/bin/env python3
import argparse
import json
import sys


def parse_number(token):
    try:
        return int(token)
    except ValueError:
        return float(token)


def main():
    parser = argparse.ArgumentParser(description="Compute a value from numbers.")
    parser.add_argument("numbers", nargs="*", type=parse_number, metavar="N")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        return 2

    if args.op == "sum":
        result = sum(args.numbers)
    elif args.op == "avg":
        result = sum(args.numbers) / len(args.numbers)
    elif args.op == "max":
        result = max(args.numbers)
    else:
        result = min(args.numbers)

    if args.json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())