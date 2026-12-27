# c02t02_mutable_default — Fix bug: add_item

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 281.7s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-26T19:59:51.354615 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| no_leak | 8/8 | ✅ |
| explicit | 8/8 | ✅ |

## Prompt

```text
The file buggy.py has a bug. Fix it in place so this spec holds:

add_item(x) returns a NEW list each call containing x plus previous items passed in the same call sequence must NOT leak between independent calls: add_item(1)==[1] and a later add_item(2)==[2]. Optional second arg lst appends to it.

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

- [Claude Code](../../../../claude-code/traces/c02_debugging/c02t02_mutable_default/TRACE.md) — 20/20

Task definition: [c02t02_mutable_default/TASK.md](../../../../../tasks/c02_debugging/c02t02_mutable_default/TASK.md)
