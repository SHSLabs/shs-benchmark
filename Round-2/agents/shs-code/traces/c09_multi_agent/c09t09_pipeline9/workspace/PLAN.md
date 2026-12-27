# Pipeline Plan — Number Stats Pipeline

A small team of three roles, wired together by `main.py`.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **API:** `parse(text: str) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Ignores non-numeric noise; empty/blank input returns `[]`.
- Knows nothing about statistics or output formatting.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- **API:** `stats(nums: list[int]) -> dict`
- Returns `{"count": int, "sum": int, "max": int | None, "min": int | None}`.
- `max`/`min` are `None` for an empty list; `count`/`sum` are `0`.
- Knows nothing about parsing or formatting.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Present statistics as a human-readable string.
- **API:** `format_stats(s: dict) -> str`
- Produces exactly `'count=<c> sum=<s> max=<max> min=<min>'`.
- Knows nothing about parsing or statistics.

## Orchestration (`main.py`)
- `run(text: str) -> str` wires the pipeline: `parse(text)` → `stats(nums)` → `format_stats(s)`.
- Each module stays independent and testable in isolation.

## Data Flow
```
text ──> parser.parse ──> list[int] ──> analyzer.stats ──> dict ──> reporter.format_stats ──> str
```
