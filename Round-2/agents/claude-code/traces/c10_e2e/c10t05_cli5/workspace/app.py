#!/usr/bin/env python3
import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description="Compute a value over a list of numbers.")
    parser.add_argument("numbers", nargs="*", type=float, help="numbers to operate on")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        return 2

    values = args.numbers
    if args.op == "sum":
        result = sum(values)
    elif args.op == "avg":
        result = sum(values) / len(values)
    elif args.op == "max":
        result = max(values)
    else:
        result = min(values)

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())