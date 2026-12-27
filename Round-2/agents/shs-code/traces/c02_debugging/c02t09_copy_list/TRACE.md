# c02t09_copy_list — Fix bug: doubled

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 290.9s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-26T21:15:46.195235 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| result | 8/8 | ✅ |
| no_mutation | 8/8 | ✅ |

## Prompt

```text
The file buggy.py has a bug. Fix it in place so this spec holds:

doubled(nums) returns a new list with each value doubled and must NOT modify the input list.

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

- [Claude Code](../../../../claude-code/traces/c02_debugging/c02t09_copy_list/TRACE.md) — 20/20

Task definition: [c02t09_copy_list/TASK.md](../../../../../tasks/c02_debugging/c02t09_copy_list/TASK.md)
