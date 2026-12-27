# c03t01_cart_discount — Feature: c03t01_cart_discount

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 420s |
| Exit code | 124 |
| Provider-error retry | True |
| Started | 2026-12-26T22:12:53.966271 |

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

- [Claude Code](../../../../claude-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) — 20/20

Task definition: [c03t01_cart_discount/TASK.md](../../../../../tasks/c03_feature/c03t01_cart_discount/TASK.md)
