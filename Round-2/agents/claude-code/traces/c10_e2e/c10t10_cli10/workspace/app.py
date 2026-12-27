#!/usr/bin/env python3
import argparse
import json
import sys


def parse_number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


def main():
    parser = argparse.ArgumentParser(description="Combine numbers with an operation.")
    parser.add_argument("numbers", nargs="*", type=parse_number, help="numbers to combine")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true", dest="as_json")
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

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())