# PLAN — number pipeline

A three-stage pipeline: text in, formatted statistics out. Each stage is its own
module with a single public function, so stages can be tested and reused
independently.

## Roles

### 1. Parser — `parser.py`
- **Entry point:** `parse(text) -> list[int]`
- **Responsibility:** turn raw text into a list of integers.
- **Rules:**
  - Accepts integers separated by commas, spaces, or any mix of the two
    (e.g. `"1, 2 3,4"` -> `[1, 2, 3, 4]`).
  - Empty or whitespace-only input yields `[]`, not an error.
  - Repeated separators (`"1,,2"`) collapse; leading/trailing separators are
    ignored.
  - A non-numeric token raises `ValueError` rather than being silently dropped
    or split apart — malformed input should be loud, not quietly wrong.
- **Owns:** tokenizing and int conversion. Knows nothing about statistics.

### 2. Analyzer — `analyzer.py`
- **Entry point:** `stats(nums) -> dict`
- **Responsibility:** compute `count`, `sum`, `max`, `min` from a list of ints.
- **Rules:**
  - Returns `{"count": int, "sum": int, "max": int | None, "min": int | None}`.
  - Empty input yields `count=0`, `sum=0`, and `max`/`min` as `None` — there is
    no meaningful extremum for an empty set.
- **Owns:** the arithmetic. Knows nothing about text or formatting.

### 3. Reporter — `reporter.py`
- **Entry point:** `format_stats(s) -> str`
- **Responsibility:** render a stats dict as a single human-readable line.
- **Rules:**
  - Exact output shape: `count=<c> sum=<s> max=<max> min=<min>`.
  - `None` extrema render as the literal string `None`.
- **Owns:** presentation only. Performs no computation.

## Wiring — `main.py`
- **Entry point:** `run(text) -> str`
- Chains the three roles: `parse` -> `stats` -> `format_stats`.
- Holds no logic of its own beyond the call sequence; it is the only module
  that imports the other three.

## Data contract

```
text: str
  -> parse      -> list[int]
  -> stats      -> dict(count, sum, max, min)
  -> format_stats -> str
```

## Verification
Run `python3 main.py` for a demo, and check the empty-input path
(`count=0 sum=0 max=None min=None`) plus a mixed-separator input.