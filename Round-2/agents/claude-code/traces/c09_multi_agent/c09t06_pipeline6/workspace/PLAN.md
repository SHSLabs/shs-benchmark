# Plan: numeric stats pipeline

A three-role pipeline that turns a blob of text into a one-line stats report.
Each role owns exactly one stage and knows nothing about the others.

## Roles

### 1. Parser (`parser.py`)
- **Responsibility:** turn raw text into data.
- **API:** `parse(text) -> list[int]`
- Accepts integers separated by commas and/or whitespace, in any mix
  (`"1, 2 3,4"` is valid). Surrounding whitespace and repeated/adjacent
  separators are ignored.
- Empty or whitespace-only input yields `[]`.
- Non-integer tokens are an input error and raise `ValueError` naming the
  offending token — silently dropping them would hide bad data.
- Owns no state, no I/O, no knowledge of statistics.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** compute statistics over a list of numbers.
- **API:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `count`/`sum` are always present; `max`/`min` are `None` for an empty list
  (there is no meaningful extremum, and `None` is more honest than a sentinel
  like `0` or `-inf`).
- Pure function: reads its input, never mutates it.

### 3. Reporter (`reporter.py`)
- **Responsibility:** render statistics as a human-readable line.
- **API:** `format_stats(s) -> str` producing
  `count=<c> sum=<s> max=<max> min=<min>`.
- Empty stats render as `count=0 sum=0 max=None min=None`.
- Pure formatting only — no computation, no parsing.

## Wiring (`main.py`)
- `run(text) -> str` chains the three roles: `parse` -> `stats` ->
  `format_stats`. It is the only module that knows the pipeline order.
- Running `main.py` directly reads stdin and prints the report, so the
  pipeline is usable from the shell.

## Data contract

```
text: str  --parse-->  list[int]  --stats-->  dict  --format_stats-->  str
```

## Verification
- `parse`: mixed separators, empty, whitespace-only, negatives, invalid token.
- `stats`: normal list, single element, empty list.
- `run`: end-to-end on a sample string and on empty input.