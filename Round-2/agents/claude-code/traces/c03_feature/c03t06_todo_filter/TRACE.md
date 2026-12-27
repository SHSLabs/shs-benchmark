# c03t06_todo_filter — Feature: c03t06_todo_filter

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 12.6s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:07:12.027889 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| todo | 16/16 | ✅ |

## Prompt

```text
File todo.py currently provides: class Todo: add(title), items() returns list of titles.

Extend it: Track done state: add(title) starts not done; complete(title) marks first matching not-done item done (return True, else False); pending() returns titles not done in order.

Keep existing behavior working. Edit todo.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t06_todo_filter/TRACE.md) — 20/20

Task definition: [c03t06_todo_filter/TASK.md](../../../../../tasks/c03_feature/c03t06_todo_filter/TASK.md)
