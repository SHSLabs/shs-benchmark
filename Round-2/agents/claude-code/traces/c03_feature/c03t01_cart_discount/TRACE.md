# c03t01_cart_discount — Feature: c03t01_cart_discount

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 17.6s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:06:10.980333 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| discount | 8/8 | ✅ |
| stack | 8/8 | ✅ |

## Prompt

```text
File cart.py currently provides: class Cart: add(price), total().

Extend it: Add method apply_discount(percent) that reduces the total by percent (0-100) for subsequent total() calls; multiple discounts stack multiplicatively. Invalid percent raises ValueError.

Keep existing behavior working. Edit cart.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) — 20/20

Task definition: [c03t01_cart_discount/TASK.md](../../../../../tasks/c03_feature/c03t01_cart_discount/TASK.md)
