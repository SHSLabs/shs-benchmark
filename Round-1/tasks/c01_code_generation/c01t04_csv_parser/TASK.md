# c01t04_csv_parser — CSV parser state machine

**Round:** [Round-1](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Implement an RFC-4180-style CSV parser in `csvparse.py` in this directory —
WITHOUT importing the stdlib `csv` module (write the state machine yourself).

Required API:
    def parse_csv(text: str) -> list[list[str]]

Must support:
- comma-separated fields, one record per line
- quoted fields with double quotes: commas, newlines and escaped quotes
  (doubled quotes, i.e. "" -> ") inside quotes must be handled
- empty fields (a,,b) and a trailing newline at the end of the input

Include a docstring. Do not create other files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) |
