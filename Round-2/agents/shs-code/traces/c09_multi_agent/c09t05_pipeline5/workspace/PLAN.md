# Pipeline Plan — parse → analyze → report

A small three-role team builds a text-to-stats pipeline. Each role owns one
module with a single, well-defined contract.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **Contract:** `parse(text: str) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Empty or whitespace-only text (and text with no numbers) returns `[]`.
- Ignores non-numeric tokens; never raises on malformed input.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over the parsed numbers.
- **Contract:** `stats(nums: list[int]) -> dict`
- Returns `{"count": int, "sum": int, "max": int | None, "min": int | None}`.
- `max` and `min` are `None` when the list is empty; `count`/`sum` are `0`.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render the stats dict as a human-readable line.
- **Contract:** `format_stats(s: dict) -> str`
- Output format: `'count=<c> sum=<s> max=<max> min=<min>'`.

### Orchestrator (`main.py`)
- **Responsibility:** Wire the pipeline together.
- **Contract:** `run(text: str) -> str` = `format_stats(stats(parse(text)))`.
- Also provides a CLI entrypoint: `python3 main.py "1, 2, 3"`.

## Data Flow
```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ str
```

## Verification
- `parse("") == []`, `parse("1, 2 3") == [1, 2, 3]`
- `stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}`
- `run("1, 2, 3") == "count=3 sum=6 max=3 min=1"`
- `run("") == "count=0 sum=0 max=None min=None"`