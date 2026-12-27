# Plan: number pipeline

A three-role pipeline that turns raw text into a formatted statistics line.

## Roles

### 1. Parser (`parser.py`)
- **Responsibility:** turn untrusted text into data.
- `parse(text) -> list[int]`
- Accepts numbers separated by commas, whitespace, or any mix of the two.
- Ignores empty tokens (e.g. `"1,,2"`, `" 1  2 "`).
- Returns `[]` for empty or whitespace-only input.
- Raises `ValueError` on a token that is not an integer — bad input is the
  caller's problem to report, not something to silently drop.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** compute statistics from parsed data.
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `count`/`sum` are `0` for an empty list; `max`/`min` are `None` (there is no
  meaningful extreme of nothing).
- Pure function: no I/O, no mutation of the input.

### 3. Reporter (`reporter.py`)
- **Responsibility:** render statistics for a human.
- `format_stats(s) -> str` producing `count=<c> sum=<s> max=<max> min=<min>`.
- Empty input renders as `count=0 sum=0 max=None min=None`.
- Formatting only — it never recomputes anything.

## Wiring (`main.py`)
- `run(text) -> str` chains the three roles: `parse` -> `stats` -> `format_stats`.
- Each role stays independent and importable on its own; `main.py` is the only
  place that knows about the pipeline order.
- `python main.py "1, 2, 3"` prints the formatted line for ad-hoc use.

## Boundaries
- Parser owns text handling; analyzer owns math; reporter owns presentation.
- No role reaches into another's concern, so each can be tested in isolation.