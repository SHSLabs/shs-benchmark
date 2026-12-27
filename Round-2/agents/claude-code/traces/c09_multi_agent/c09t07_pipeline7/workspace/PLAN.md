# Plan: number-stats pipeline

Three roles, one file each, wired together by `main.py`.

## Roles

### Parser (`parser.py`)
- `parse(text) -> list[int]`
- Accepts numbers separated by commas and/or whitespace (any mix).
- Strips surrounding whitespace; ignores empty tokens.
- Empty or whitespace-only input returns `[]`.
- Raises `ValueError` on a non-numeric token.

### Analyzer (`analyzer.py`)
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `count`/`sum` are `0` for an empty list; `max`/`min` are `None`.
- Pure function: does not mutate its input.

### Reporter (`reporter.py`)
- `format_stats(s) -> str`
- Renders exactly `count=<c> sum=<s> max=<max> min=<min>`.
- Empty stats render as `count=0 sum=0 max=None min=None`.

## Wiring (`main.py`)
- `run(text) -> str` chains parse -> stats -> format_stats.
- `__main__` block reads stdin (or argv) and prints the report.

## Data flow

```
text --parse--> list[int] --stats--> dict --format_stats--> str
```