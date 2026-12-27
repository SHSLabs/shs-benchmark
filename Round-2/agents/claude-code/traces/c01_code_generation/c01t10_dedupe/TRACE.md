# c01t10_dedupe — Implement dedupe(lst)

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 26.2s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:01:09.905315 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| exists | 4/4 | ✅ |
| case1 | 5/5 | ✅ |
| case2 | 5/5 | ✅ |
| case3 | 6/6 | ✅ |

## Prompt

```text
Create solution.py in the current directory implementing exactly:

dedupe(lst)

Return list with duplicates removed keeping first occurrence order. Elements may be unhashable (lists/dicts).

Only solution.py is needed. Make sure it imports cleanly with no side effects.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c01_code_generation/c01t10_dedupe/TRACE.md) — 20/20

Task definition: [c01t10_dedupe/TASK.md](../../../../../tasks/c01_code_generation/c01t10_dedupe/TASK.md)
