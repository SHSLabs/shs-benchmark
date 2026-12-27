# app.py — numbers CLI

Compute `sum`, `avg`, `max`, or `min` over numbers passed as positional arguments.

## Usage

```
python3 app.py [numbers ...] [--op {sum,avg,max,min}] [--json]
```

- `numbers` — one or more numbers (positional, floats accepted)
- `--op` — operation to perform: `sum` (default), `avg`, `max`, `min`
- `--json` — print the result as JSON: `{"op": <op>, "result": <value>}`

## Examples

```console
$ python3 app.py 1 2 3
6.0

$ python3 app.py --op avg 2 4
3.0

$ python3 app.py --op max 5 2 9
9.0

$ python3 app.py --op min --json 5 2 9
{"op": "min", "result": 2.0}

$ python3 app.py --op avg --json 2 4
{"op": "avg", "result": 3.0}
```

## Error handling

With no numbers provided, the CLI prints `no numbers` to stderr and exits with code 2:

```console
$ python3 app.py
no numbers        # on stderr
$ echo $?
2
```

Invalid `--op` values are rejected by argparse with exit code 2.

## Tests

```console
$ python3 -m pytest tests/ -q
10 passed
```