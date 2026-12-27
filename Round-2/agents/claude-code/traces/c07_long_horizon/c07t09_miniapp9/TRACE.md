# c07t09_miniapp9 — Mini shop app #9

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 35.0s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T05:07:36.466000 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| cart_math | 8/8 | ✅ |
| receipt | 8/8 | ✅ |
| files | 4/4 | ✅ |

## Prompt

```text
Build a small shop app in the current directory with three modules:
1) models.py: class Item(name, price, qty=1) with subtotal() = round(price*qty,2).
2) cart.py: TAX_RATE = 9/100; class Cart with add(name,price,qty=1), subtotal(), total() = round(subtotal*(1+TAX_RATE),2), count() = total quantity.
3) report.py: receipt(cart) returns lines 'name xqty = subtotal' (2 decimals) per item plus final line 'TOTAL <total 2 decimals>'.
All modules must import cleanly.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c07_long_horizon/c07t09_miniapp9/TRACE.md) — 20/20

Task definition: [c07t09_miniapp9/TASK.md](../../../../../tasks/c07_long_horizon/c07t09_miniapp9/TASK.md)
