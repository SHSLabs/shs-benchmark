# Plan

Three roles, each owning one file. Data flows left to right: text -> ints -> stats -> string.

## Parser (`parser.py`)
- `parse(text) -> list[int]`
- Splits on commas and whitespace; ignores empty tokens.
- Returns `[]` for empty or whitespace-only input.

## Analyzer (`analyzer.py`)
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `max` and `min` are `None` when `nums` is empty; `count` and `sum` are `0`.

## Reporter (`reporter.py`)
- `format_stats(s) -> str` producing `count=<c> sum=<s> max=<max> min=<min>`.
- Renders `None` as the literal string `None`.

## Wiring (`main.py`)
- `run(text)` chains `parse` -> `stats` -> `format_stats` and returns the formatted string.