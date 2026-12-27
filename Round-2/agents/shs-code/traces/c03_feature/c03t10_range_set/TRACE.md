# c03t10_range_set — Feature: c03t10_range_set

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 345.6s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T00:37:44.358611 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| rangeset | 16/16 | ✅ |

## Prompt

```text
File rangeset.py currently provides: class RangeSet: add(lo,hi) inclusive ints, contains(x).

Extend it: Add size() = number of distinct integers covered (overlaps counted once) and merge behavior must hold for overlapping/adjacent ranges.

Keep existing behavior working. Edit rangeset.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [Claude Code](../../../../claude-code/traces/c03_feature/c03t10_range_set/TRACE.md) — 20/20

Task definition: [c03t10_range_set/TASK.md](../../../../../tasks/c03_feature/c03t10_range_set/TASK.md)
