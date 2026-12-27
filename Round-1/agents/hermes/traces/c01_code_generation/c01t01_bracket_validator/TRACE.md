# c01t01_bracket_validator — Bracket validator

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 49.6s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T14:00:45.083655 |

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
- [OpenHands](../../../../openhands/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) — 20/20

Task definition: [c01t01_bracket_validator/TASK.md](../../../../../tasks/c01_code_generation/c01t01_bracket_validator/TASK.md)
