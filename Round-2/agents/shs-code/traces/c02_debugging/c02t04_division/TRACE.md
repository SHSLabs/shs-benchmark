# c02t04_division — Fix bug: average

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 409.9s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-26T20:09:45.343942 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| case1 | 5/5 | ✅ |
| case2 | 5/5 | ✅ |
| case3 | 6/6 | ✅ |

## Prompt

```text
The file buggy.py has a bug. Fix it in place so this spec holds:

average(nums) returns float average; empty list returns 0.0 (must not raise).

Keep the same function name and signature.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [Claude Code](../../../../claude-code/traces/c02_debugging/c02t04_division/TRACE.md) — 20/20

Task definition: [c02t04_division/TASK.md](../../../../../tasks/c02_debugging/c02t04_division/TASK.md)
