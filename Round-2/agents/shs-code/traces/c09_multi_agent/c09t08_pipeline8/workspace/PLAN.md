# Pipeline Plan — parse → analyze → report

Three roles, one file each, wired together by `main.py`.

## 1. Parser (`parser.py`)
- **Responsibility:** turn raw text into data.
- `parse(text) -> list[int]`
- Splits on commas and/or whitespace (any mix, e.g. `"1, 2 3,4"`).
- Ignores empty tokens; returns `[]` for empty/blank input.
- Raises `ValueError` on non-integer tokens.

## 2. Analyzer (`analyzer.py`)
- **Responsibility:** compute statistics over the parsed numbers.
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- Empty input → `{"count": 0, "sum": 0, "max": None, "min": None}`.

## 3. Reporter (`reporter.py`)
- **Responsibility:** render the stats dict as a human-readable line.
- `format_stats(s) -> str` producing exactly `'count=<c> sum=<s> max=<max> min=<min>'`.

## Wiring (`main.py`)
- `run(text) -> str`: `parse(text)` → `stats(nums)` → `format_stats(s)`.
- Also runnable as a CLI: `python3 main.py "1, 2 3"` prints the report line.

## Data flow
```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ str
```

## Usage example
```python
from main import run
run("1, 2 3,4")  # -> 'count=4 sum=10 max=4 min=1'
run("")          # -> 'count=0 sum=0 max=None min=None'
```
CLI: `python3 main.py "1, 2 3"`

## Verification
- `python3 -m compileall parser.py analyzer.py reporter.py main.py` — clean.
- `python3 -m pytest test_pipeline.py -q` — 13 passed (parser edge cases,
  analyzer empty/single/multi, reporter exact format, end-to-end).