import argparse
import json
import sys


def parse_number(text):
    value = float(text)
    return int(value) if value.is_integer() else value


def main():
    parser = argparse.ArgumentParser(description="Compute a result over numbers.")
    parser.add_argument("numbers", nargs="*", type=parse_number)
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        sys.exit(2)

    ops = {
        "sum": sum,
        "avg": lambda xs: sum(xs) / len(xs),
        "max": max,
        "min": min,
    }
    result = ops[args.op](args.numbers)

    if args.json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)


if __name__ == "__main__":
    main()