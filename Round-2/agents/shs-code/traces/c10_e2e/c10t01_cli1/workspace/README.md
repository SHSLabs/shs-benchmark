# app.py — CLI Calculator

A small command-line calculator that computes `sum`, `avg`, `max`, or `min`
over a list of numbers.

## Usage

```
python3 app.py [--op {sum,avg,max,min}] [--json] NUM [NUM ...]
```

| Argument | Description |
|---|---|
| `NUM ...` | One or more numbers (positional, parsed as floats) |
| `--op` | Operation: `sum` (default), `avg`, `max`, `min` |
| `--json` | Print the result as JSON: `{"op": <op>, "result": <value>}` |

## Examples

```bash
# Default op is sum — prints just the result value
$ python3 app.py 1 2 3
6.0

# Average with JSON output
$ python3 app.py --op avg --json 2 4
{"op": "avg", "result": 3.0}

# Max / min
$ python3 app.py --op max 5 2 9
9.0
$ python3 app.py --op min 5 2 9
2.0
```

## Error behavior

With no numbers provided, the CLI prints `no numbers` to **stderr** and
exits with code **2**:

```bash
$ python3 app.py
no numbers        # on stderr
$ echo $?
2
```

Invalid `--op` values are rejected by argparse with a non-zero exit code.

## Tests

```bash
python3 -m unittest discover -s tests -v
```