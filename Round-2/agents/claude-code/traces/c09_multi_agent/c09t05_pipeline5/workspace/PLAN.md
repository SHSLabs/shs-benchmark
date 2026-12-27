# Plan: number pipeline

A three-role pipeline. Each role owns one stage and talks to the next only
through a fixed data shape, so any stage can be swapped or tested alone.

```
text --[parser]--> list[int] --[analyzer]--> dict --[reporter]--> str
```

## Roles

### 1. Parser — `parser.py`
- **Owns:** turning raw text into numbers.
- **Interface:** `parse(text) -> list[int]`
- **Responsibilities:**
  - Accept commas and/or whitespace as separators, in any mix (`"1, 2 3,4"`).
  - Return `[]` for empty or whitespace-only input.
  - Know nothing about statistics or output formatting.

### 2. Analyzer — `analyzer.py`
- **Owns:** computing the numbers.
- **Interface:** `stats(nums) -> dict` with keys `count`, `sum`, `max`, `min`.
- **Responsibilities:**
  - Return `{"count": 0, "sum": 0, "max": None, "min": None}` for an empty list.
  - Otherwise report length, total, and extremes.
  - Know nothing about where the numbers came from or how they are displayed.

### 3. Reporter — `reporter.py`
- **Owns:** presentation.
- **Interface:** `format_stats(s) -> str`
- **Responsibilities:**
  - Render a stats dict as `count=<c> sum=<s> max=<max> min=<min>`.
  - Render `None` extremes literally, so an empty run reads
    `count=0 sum=0 max=None min=None`.
  - Know nothing about parsing or arithmetic.

## Wiring — `main.py`
- **Owns:** composition only.
- **Interface:** `run(text) -> str`
- **Responsibilities:** chain `parse` -> `stats` -> `format_stats` and return
  the string. Holds no logic of its own; if `run` grows a branch, a rule has
  leaked into the wrong layer.

## Contract summary

| Stage  | In            | Out                          |
| ------ | ------------- | ---------------------------- |
| parse  | `str`         | `list[int]`                  |
| stats  | `list[int]`   | `dict` (count/sum/max/min)   |
| format | `dict`        | `str`                        |