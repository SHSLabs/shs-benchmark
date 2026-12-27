# c03t05_bank_transfer — Feature: c03t05_bank_transfer

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 420s |
| Exit code | 124 |
| Provider-error retry | True |
| Started | 2026-12-26T22:53:42.351080 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| transfer | 8/8 | ✅ |
| insufficient | 8/8 | ✅ |

## Prompt

```text
File bank.py currently provides: class Account: deposit(a), balance().

Extend it: Add withdraw(a) (raise ValueError if insufficient or a<=0) and transfer(other,a) moving money with same validation, atomic on failure.

Keep existing behavior working. Edit bank.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [Claude Code](../../../../claude-code/traces/c03_feature/c03t05_bank_transfer/TRACE.md) — 20/20

Task definition: [c03t05_bank_transfer/TASK.md](../../../../../tasks/c03_feature/c03t05_bank_transfer/TASK.md)
