# Plan: number-stats pipeline

A three-stage pipeline that turns free-form text into a one-line statistics report.
Each stage is a separate module with a single responsibility; `main.py` is the only
place that knows the stages exist in order.

## Roles

### 1. Parser — `parser.py`
- **Entry point:** `parse(text) -> list[int]`
- **Responsibility:** turn comma- and/or space-separated text into a list of integers.
- **Rules:**
  - Commas and whitespace are interchangeable separators; runs of either collapse.
  - Empty or separator-only input yields `[]` (never raises).
  - Non-numeric tokens are skipped rather than treated as an error.
- **Owns:** nothing downstream. It does not know stats exist.

### 2. Analyzer — `analyzer.py`
- **Entry point:** `stats(nums) -> dict`
- **Responsibility:** reduce a list of ints to `{"count", "sum", "max", "min"}`.
- **Rules:**
  - `count` and `sum` are always present; `sum` of `[]` is `0`.
  - `max` and `min` are `None` for an empty list, never an exception.
- **Owns:** the shape of the stats dict. It does not know how text was parsed or
  how the result is displayed.

### 3. Reporter — `reporter.py`
- **Entry point:** `format_stats(s) -> str`
- **Responsibility:** render a stats dict as a single line.
- **Rules:**
  - Exact format: `count=<c> sum=<s> max=<max> min=<min>`.
  - `None` renders as the literal string `None`.
- **Owns:** presentation only. No computation.

## Wiring — `main.py`
- **Entry point:** `run(text) -> str`
- Composes the three stages: `parse` -> `stats` -> `format_stats`.
- Also a CLI: `python main.py "1, 2 3"` prints the report line.

## Data contract

```
text: str  ->  list[int]  ->  dict{count:int, sum:int, max:int|None, min:int|None}  ->  str
```

The stages are pure functions with no shared state, so each can be tested alone.