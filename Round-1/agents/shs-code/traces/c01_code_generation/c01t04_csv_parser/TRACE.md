# c01t04_csv_parser — CSV parser state machine

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 405.0s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T10:53:53.760598 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| csvparse.py exists | 2/2 | ✅ |
| hidden pytest suite | 16/16 | ✅ |
| ↳ passed | | |
| does not just import stdlib csv | 2/2 | ✅ |
| ↳ task requires implementing the parser yourself | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c01_code_generation/c01t04_csv_parser/TRACE.md) — 20/20

Task definition: [c01t04_csv_parser/TASK.md](../../../../../tasks/c01_code_generation/c01t04_csv_parser/TASK.md)
