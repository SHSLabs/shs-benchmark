# c01t01_bracket_validator — Bracket validator

**Agent:** [OpenHands 1.11.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 31.9s |
| Exit code | 3 |
| Provider-error retry | False |
| Started | 2026-10-04T10:33:50.768334 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| solution.py exists | 2/2 | ✅ |
| hidden pytest suite | 18/18 | ✅ |
| ↳ all hidden tests passed | | |

## Prompt

```text
Implement a bracket validator in the file `solution.py` in this directory.

Required API:
    def is_balanced(s: str) -> bool

Rules:
- It must handle three bracket types: (), [], {}
- Every opening bracket must be closed by the same type in LIFO order
- Non-bracket characters must be ignored
- An empty string is balanced
Return True when balanced, False otherwise. Use an explicit stack (no recursion
on each character). Add a brief docstring. Do not create any other files.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) — 20/20

Task definition: [c01t01_bracket_validator/TASK.md](../../../../../tasks/c01_code_generation/c01t01_bracket_validator/TASK.md)
