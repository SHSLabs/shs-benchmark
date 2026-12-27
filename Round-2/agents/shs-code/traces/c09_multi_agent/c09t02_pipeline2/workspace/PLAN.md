# Pipeline Plan — Three-Role Team

A small text-to-stats pipeline delivered as three cooperating roles plus a
wiring entry point.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- `parse(text) -> list[int]`
- Accepts comma-separated and/or space-separated numbers (mixed allowed).
- Ignores empty tokens; strips whitespace.
- Empty or whitespace-only input returns `[]`.
- Raises `ValueError` on non-numeric tokens.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- Empty input returns `{"count": 0, "sum": 0, "max": None, "min": None}`.
- Pure function: no I/O, no mutation of the input list.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render statistics as a human-readable line.
- `format_stats(s) -> str` producing exactly
  `'count=<c> sum=<s> max=<max> min=<min>'`.
- `None` max/min render as `None` (empty-input case).

### Wiring (`main.py`)
- `run(text)` chains parse → stats → format_stats and returns the report string.

## Data Flow
```
text ──parse()──▶ list[int] ──stats()──▶ dict ──format_stats()──▶ str
```

## Verification
- Unit tests for each module (`test_pipeline.py`), run with `python3 -m pytest`
  or `python3 test_pipeline.py`.
