# Pipeline Plan — Number Stats Pipeline

A small three-role team processes raw text into a formatted statistics report.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **API:** `parse(text) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Ignores non-numeric noise; empty/blank input yields `[]`.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- **API:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- Empty input yields `count=0`, `sum=0`, and `max`/`min` as `None`.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render statistics as a human-readable line.
- **API:** `format_stats(s) -> str`
- Output format: `'count=<c> sum=<s> max=<max> min=<min>'`.

## Orchestration (`main.py`)
- `run(text)` wires the pipeline: `parse(text)` → `stats(nums)` → `format_stats(s)`.
- Each role stays independent and testable; `main.py` is the only glue.

## Data Flow
```
text ──▶ parser.parse ──▶ list[int] ──▶ analyzer.stats ──▶ dict ──▶ reporter.format_stats ──▶ str
```

## Verification Status
- **Test suite:** `python3 -m pytest -q` → **16 passed** (test_parser.py, test_analyzer.py, test_reporter.py, test_main.py).
- **Compile check:** `python3 -m py_compile` on all modules and tests → clean.
- **End-to-end:** `python3 main.py` → `count=4 sum=10 max=4 min=1` and `count=0 sum=0 max=None min=None`.
- **Status: ✅ VERIFIED**
