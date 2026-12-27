# c03t03_counter_most — Feature: c03t03_counter_most

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 400.5s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-26T22:42:18.169004 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| most_common | 10/10 | ✅ |
| tie | 6/6 | ✅ |

## Prompt

```text
File counter.py currently provides: class Counter: add(word), count(word).

Extend it: Add most_common(n) returning list of (word,count) sorted by count desc, then word asc, top n.

Keep existing behavior working. Edit counter.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [Claude Code](../../../../claude-code/traces/c03_feature/c03t03_counter_most/TRACE.md) — 20/20

Task definition: [c03t03_counter_most/TASK.md](../../../../../tasks/c03_feature/c03t03_counter_most/TASK.md)
