# Pipeline Plan — Text → Stats → Report

A small three-role team builds a data pipeline. Each role owns one module and
communicates only through the shared data contract below.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Input:** raw `text` (str)
- **Output:** `list[int]`
- **Responsibility:** split text on commas and/or whitespace, convert tokens to
  ints, ignore empty tokens. Empty/blank text → `[]`.
- **Contract:** `parse(text) -> list[int]`

### 2. Analyzer (`analyzer.py`)
- **Input:** `list[int]` from the parser
- **Output:** `dict` with keys `count`, `sum`, `max`, `min`
- **Responsibility:** compute statistics. For an empty list: `count=0`,
  `sum=0`, `max=None`, `min=None`.
- **Contract:** `stats(nums) -> {"count": int, "sum": int, "max": int|None, "min": int|None}`

### 3. Reporter (`reporter.py`)
- **Input:** stats `dict` from the analyzer
- **Output:** formatted `str`
- **Responsibility:** render stats as a single line:
  `count=<c> sum=<s> max=<max> min=<min>` (None values render as `None`).
- **Contract:** `format_stats(s) -> str`

## Orchestration (`main.py`)
- `run(text)` wires the pipeline: `parse(text)` → `stats(nums)` →
  `format_stats(s)` and returns the final report string.

## Data Flow
```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ report str
```

## Usage
```python
from main import run
run("1, 2, 3, 4, 5")   # -> 'count=5 sum=15 max=5 min=1'
run("")                # -> 'count=0 sum=0 max=None min=None'
```
CLI: `python3 main.py "3, 1, 4, 1, 5"` → `count=5 sum=14 max=5 min=1`

## Verification Results
- `python3 -m compileall` — clean on all modules.
- `python3 test_pipeline.py` — 12/12 tests PASS (parser: empty/whitespace/
  comma/space/mixed/negatives; analyzer: empty/single/multi; reporter:
  populated/None rendering; integration: comma/space/mixed/empty).