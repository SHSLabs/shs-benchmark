# c03t05_bank_transfer — Feature: c03t05_bank_transfer

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 11.6s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:07:00.326595 |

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

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t05_bank_transfer/TRACE.md) — 20/20

Task definition: [c03t05_bank_transfer/TASK.md](../../../../../tasks/c03_feature/c03t05_bank_transfer/TASK.md)
