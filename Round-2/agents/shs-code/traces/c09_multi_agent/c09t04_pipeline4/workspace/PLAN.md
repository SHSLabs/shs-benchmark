# Pipeline Plan — parse → analyze → report

A small three-role team processes numeric text into a formatted statistics line.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **API:** `parse(text) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Empty (or whitespace-only) input returns `[]`.
- Ignores non-numeric tokens; no side effects.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- **API:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- Empty list → `{"count": 0, "sum": 0, "max": None, "min": None}`.
- Pure function; does not mutate its input.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render statistics as a human-readable string.
- **API:** `format_stats(s) -> str`
- Output format: `count=<c> sum=<s> max=<max> min=<min>`.

### Orchestrator (`main.py`)
- **Responsibility:** Wire the pipeline together.
- **API:** `run(text) -> str` — `parse(text)` → `stats(nums)` → `format_stats(s)`.

## Data Flow

```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ "count=... sum=... max=... min=..."
```

## Usage

```python
from main import run
run("1, 2 3, 4")   # -> "count=4 sum=10 max=4 min=1"
run("")            # -> "count=0 sum=0 max=None min=None"
```

CLI: `python3 main.py "10, 20 30"` → `count=3 sum=60 max=30 min=10`

## Verification

Verified with an inline assertion suite (10/10 passed): empty/whitespace input,
mixed separators, negatives, non-numeric tokens, single value, exact output
strings for populated and empty stats, and end-to-end `run(text)`.
