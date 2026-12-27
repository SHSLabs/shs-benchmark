import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description="Compute a result over numbers.")
    parser.add_argument("numbers", nargs="*", type=float)
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        sys.exit(2)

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


if __name__ == "__main__":
    main()