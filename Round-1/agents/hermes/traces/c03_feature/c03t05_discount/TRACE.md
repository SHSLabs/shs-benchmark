# c03t05_discount — Inventory discounts

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 56.5s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T14:54:58.848254 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| inventory.py exists | 2/2 | ✅ |
| discount feature + bounds validation + regression | 18/18 | ✅ |
| ↳ passed | | |

## Prompt

```text
This directory contains a small inventory package: `inventory.py` (class
Inventory) and `test_inventory.py` (existing, passing tests).

Add a NEW feature to the Inventory class:

percentage discounting:
    def apply_discount(self, sku: str, pct: float) -> None
        # sets a discount percentage (0 <= pct <= 100) for that sku
        # raises ValueError for unknown sku or pct outside 0..100
    def price_with_discount(self, sku: str) -> float
        # current unit price after the sku's discount (no discount set = full price)

Requirements:
- Existing methods and their behavior must remain unchanged
- Existing tests must keep passing
- Add at least 3 new tests for discounting to test_inventory.py (append only)
- Run the full suite and make sure everything passes
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t05_discount/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c03_feature/c03t05_discount/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c03_feature/c03t05_discount/TRACE.md) — 20/20

Task definition: [c03t05_discount/TASK.md](../../../../../tasks/c03_feature/c03t05_discount/TASK.md)
