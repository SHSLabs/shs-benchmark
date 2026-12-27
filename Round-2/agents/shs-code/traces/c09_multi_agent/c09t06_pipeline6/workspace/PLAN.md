# Pipeline Plan — Number Stats Pipeline

A small three-role team builds a text → statistics → report pipeline.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **API:** `parse(text) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Empty or whitespace-only input returns `[]`.
- Ignores non-numeric tokens; no side effects, no formatting concerns.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics from parsed data.
- **API:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `count`/`sum` are always numbers (`0` for empty input).
- `max`/`min` are `None` when the list is empty.
- Pure function: consumes a list of ints, returns a dict, mutates nothing.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render statistics as a human-readable report line.
- **API:** `format_stats(s) -> str`
- Output format: `'count=<c> sum=<s> max=<max> min=<min>'`.
- Pure formatting only; never computes or alters values.

## Orchestration (`main.py`)
- `run(text)` wires the pipeline: `parse(text)` → `stats(nums)` → `format_stats(s)`.
- Returns the final report string; each stage stays independently testable.

## Data Flow
```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ report string
```