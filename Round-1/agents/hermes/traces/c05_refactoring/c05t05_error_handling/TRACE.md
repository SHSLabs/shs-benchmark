# c05t05_error_handling — Type exception handling

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c05_refactoring](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 26.2s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T15:34:19.961092 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| loader.py exists | 2/2 | ✅ |
| no bare except remains | 6/6 | ✅ |
| typed exception behavior (hidden tests) | 10/10 | ✅ |
| ↳ passed | | |
| get() catches only KeyError/TypeError | 2/2 | ✅ |

## Prompt

```text
Refactor `loader.py` in this directory. Read HINT.md first. Replace every bare `except:` with precise typed exception handling per the required behavior. All other behavior must stay the same. Verify with quick tests before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c05_refactoring/c05t05_error_handling/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c05_refactoring/c05t05_error_handling/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c05_refactoring/c05t05_error_handling/TRACE.md) — 20/20

Task definition: [c05t05_error_handling/TASK.md](../../../../../tasks/c05_refactoring/c05t05_error_handling/TASK.md)
