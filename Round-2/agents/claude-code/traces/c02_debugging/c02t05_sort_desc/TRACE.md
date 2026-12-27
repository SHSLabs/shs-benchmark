# c02t05_sort_desc — Fix bug: top3

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 10.9s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:03:48.233089 |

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

top3(nums) returns the 3 largest values in descending order (fewer if list shorter).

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

- [SHS-Code](../../../../shs-code/traces/c02_debugging/c02t05_sort_desc/TRACE.md) — 20/20

Task definition: [c02t05_sort_desc/TASK.md](../../../../../tasks/c02_debugging/c02t05_sort_desc/TASK.md)
