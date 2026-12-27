import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description="Compute a result over numbers.")
    parser.add_argument("numbers", nargs="*", type=float, help="Numbers to operate on")
    parser.add_argument("--op", choices=["sum", "avg", "max", "min"], default="sum")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    if not args.numbers:
        print("no numbers", file=sys.stderr)
        sys.exit(2)

    nums = args.numbers
    if args.op == "sum":
        result = sum(nums)
    elif args.op == "avg":
        result = sum(nums) / len(nums)
    elif args.op == "max":
        result = max(nums)
    else:
        result = min(nums)

    if args.as_json:
        print(json.dumps({"op": args.op, "result": result}))
    else:
        print(result)


if __name__ == "__main__":
    main()