# Plan: number-stats pipeline

A three-role pipeline that turns a blob of text into a one-line statistics report.
Each role owns exactly one stage and knows nothing about the stages around it.

## Roles

### 1. Parser — `parser.py`
- **Responsibility:** turn raw text into data. Nothing else.
- **Interface:** `parse(text) -> list[int]`
- **Rules:**
  - Accepts numbers separated by commas and/or whitespace, in any mix (`"1, 2 3,4"`).
  - Empty or whitespace-only input yields `[]`, never an error.
  - A non-numeric token is skipped rather than raising — the parser is tolerant of
    messy input, and the analyzer must not have to defend against it.
  - Returns a new list; never mutates or aliases its input.

### 2. Analyzer — `analyzer.py`
- **Responsibility:** compute statistics from data. No text handling, no formatting.
- **Interface:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- **Rules:**
  - `count` is the number of values; `sum` is their total.
  - `max` and `min` are `None` for an empty list (there is no sensible numeric
    sentinel that isn't a lie); `count` and `sum` are `0`.
  - Pure function: reads the list, returns a fresh dict, leaves the input untouched.

### 3. Reporter — `reporter.py`
- **Responsibility:** render statistics as a human-readable line. No computation.
- **Interface:** `format_stats(s) -> str`
- **Rules:**
  - Exact output shape: `count=<c> sum=<s> max=<max> min=<min>`.
  - `None` max/min render as the literal `max=None min=None` via normal `str()`.
  - Formatting only — it must not recompute or second-guess the analyzer.

## Wiring — `main.py`
- `run(text) -> str` composes the three stages in order: `parse` -> `stats` ->
  `format_stats`, and returns the report line.
- `main.py` is the only module that knows all three roles exist; the roles never
  import each other.

## Data contract between roles
`text: str` --parse--> `list[int]` --stats--> `dict{count,sum,max,min}` --format_stats--> `str`

## Verification
Run `python3 main.py` for a smoke test, and exercise the edge cases directly:
empty input, whitespace-only input, mixed separators, negatives, single value,
and non-numeric tokens.