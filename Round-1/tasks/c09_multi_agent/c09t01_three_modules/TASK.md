# c09t01_three_modules — 3 modules + integration

**Round:** [Round-1](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Multi-part engineering task - decompose it (implement the three modules
independently, then integrate). This directory is the workspace.

Module 1 - `textutils.py`:
    def word_count(text: str) -> int        # whitespace-separated tokens

Module 2 - `validators.py`:
    def is_email(s: str) -> bool            # simple practical check: x@y.z

Module 3 - `formatters.py`:
    def as_table(rows: list[list[str]]) -> str
        # renders a Markdown-style table, first row = header

Integration - `main.py`:
    def build_report(text: str) -> str
        # uses ALL three modules: counts words (module 1), extracts candidate
        # emails from the text and validates them (module 2), and renders a
        # summary table [metric, value] including word count and found valid
        # emails (module 3). Returns the rendered table string.

Verify: each module standalone + the integration path before finishing.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t01_three_modules/TRACE.md) |
| OpenHands 1.11.0 | 6/20 | [TRACE.md](../../../agents/openhands/traces/c09_multi_agent/c09t01_three_modules/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c09_multi_agent/c09t01_three_modules/TRACE.md) |
| Hermes Agent git.8b66a51 | 0/20 | [TRACE.md](../../../agents/hermes/traces/c09_multi_agent/c09t01_three_modules/TRACE.md) |
