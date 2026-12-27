# Pipeline Plan — Text → Stats → Report

A small three-role team processes numeric text into a formatted statistics report.

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- **Contract:** `parse(text) -> list[int]`
- Extracts integers from comma- and/or space-separated text.
- Ignores surrounding whitespace; empty or whitespace-only input returns `[]`.
- No knowledge of statistics or formatting — parsing only.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- **Contract:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- `count`/`sum` are always ints (`0` for empty input).
- `max`/`min` are `None` when the list is empty.
- No knowledge of text parsing or output formatting — analysis only.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render statistics as a human-readable line.
- **Contract:** `format_stats(s) -> str` producing exactly
  `'count=<c> sum=<s> max=<max> min=<min>'`.
- Pure formatting; no computation.

### Orchestrator (`main.py`)
- Wires the pipeline: `run(text) = format_stats(stats(parse(text)))`.

## Data Flow

```
text ──parse()──▶ list[int] ──stats()──▶ dict ──format_stats()──▶ str
```