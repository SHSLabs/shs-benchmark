# PLAN — Number Pipeline (3-role team)

## Roles & Responsibilities

### 1. Parser (`parser.py`)
- **Responsibility:** Turn raw text into clean data.
- `parse(text) -> list[int]` — extract integers from comma- and/or space-separated text.
- Ignores extra whitespace; empty/blank input returns `[]`.

### 2. Analyzer (`analyzer.py`)
- **Responsibility:** Compute statistics over parsed numbers.
- `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- For an empty list: `count=0`, `sum=0`, `max=None`, `min=None`.

### 3. Reporter (`reporter.py`)
- **Responsibility:** Render stats as a human-readable string.
- `format_stats(s) -> 'count=<c> sum=<s> max=<max> min=<min>'`.

### Wiring (`main.py`)
- `run(text)` chains parse → stats → format_stats and returns the report string.

## Data Flow
```
text ──parse──▶ list[int] ──stats──▶ dict ──format_stats──▶ report string
```

## File Map
| File | Role | Contract |
|------|------|----------|
| `parser.py` | Parser | `parse(text) -> list[int]` |
| `analyzer.py` | Analyzer | `stats(nums) -> dict(count, sum, max, min)` |
| `reporter.py` | Reporter | `format_stats(s) -> str` |
| `main.py` | Wiring | `run(text) -> str` |
| `test_parser.py` | Tests | parser unit tests |
| `test_analyzer.py` | Tests | analyzer unit tests |
| `test_reporter.py` | Tests | reporter unit tests |
| `test_integration.py` | Tests | end-to-end `run()` tests |

## Verification
- parser: mixed separators, whitespace, empty string.
- analyzer: populated list and empty list (None semantics).
- reporter: exact output format.
- main: end-to-end `run()` check.

Run the full suite:
```bash
python3 -m pytest -q
```
Result: **18 passed**.