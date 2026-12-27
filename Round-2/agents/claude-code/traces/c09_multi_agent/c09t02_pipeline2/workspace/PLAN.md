# Plan

Three roles, each owning one file. Data flows left to right: text → ints → stats dict → string.

## Roles

### Parser (`parser.py`)
- `parse(text) -> list[int]`
- Splits on commas and/or whitespace; ignores empty tokens.
- Returns `[]` for empty or whitespace-only input.
- Raises `ValueError` on non-numeric tokens.

### Analyzer (`analyzer.py`)
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `max` and `min` are `None` when `nums` is empty; `count` and `sum` are `0`.

### Reporter (`reporter.py`)
- `format_stats(s) -> str`
- Output format: `count=<c> sum=<s> max=<max> min=<min>`.
- Renders `None` as the literal string `None`.

## Wiring (`main.py`)
- `run(text) -> str` chains `parse` → `stats` → `format_stats`.
- CLI entry point reads stdin or `sys.argv[1]` and prints the result.