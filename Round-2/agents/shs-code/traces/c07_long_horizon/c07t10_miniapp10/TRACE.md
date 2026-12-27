# c07t10_miniapp10 — Mini shop app #10

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 226.3s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T02:59:52.525324 |
| Re-verified | {'at': '2026-12-27T04:45:46.403005+00:00', 'reason': 'JD-approved c07 verifier fix 2026-12-27: receipt() returning list of lines accepted (prompt said returns lines); old verifier required string', 'original_points': 12, 'original_passed': False} |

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
2) cart.py: TAX_RATE = 10/100; class Cart with add(name,price,qty=1), subtotal(), total() = round(subtotal*(1+TAX_RATE),2), count() = total quantity.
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

- [Claude Code](../../../../claude-code/traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) — 20/20

Task definition: [c07t10_miniapp10/TASK.md](../../../../../tasks/c07_long_horizon/c07t10_miniapp10/TASK.md)
