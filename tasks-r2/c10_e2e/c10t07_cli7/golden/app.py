import argparse, json, sys
def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('numbers', nargs='*', type=float)
    p.add_argument('--op', choices=['sum','avg','max','min'], default='sum')
    p.add_argument('--json', action='store_true')
    a = p.parse_args(argv)
    nums = a.numbers
    if not nums:
        print('no numbers', file=sys.stderr); return 2
    val = {'sum': sum(nums), 'avg': sum(nums)/len(nums), 'max': max(nums), 'min': min(nums)}[a.op]
    if a.json: print(json.dumps({'op': a.op, 'result': val}))
    else: print(val)
    return 0
if __name__ == '__main__':
    sys.exit(main())
