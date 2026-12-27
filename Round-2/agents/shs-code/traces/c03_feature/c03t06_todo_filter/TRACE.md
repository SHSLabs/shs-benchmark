# c03t06_todo_filter — Feature: c03t06_todo_filter

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 420s |
| Exit code | 124 |
| Provider-error retry | True |
| Started | 2026-12-26T23:16:12.858891 |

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

- [Claude Code](../../../../claude-code/traces/c03_feature/c03t06_todo_filter/TRACE.md) — 20/20

Task definition: [c03t06_todo_filter/TASK.md](../../../../../tasks/c03_feature/c03t06_todo_filter/TASK.md)
