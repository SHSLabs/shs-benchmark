# c03t02_remove_stock — Inventory stock removal

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 18.5s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T14:44:01.648510 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| inventory.py exists | 2/2 | ✅ |
| remove_stock feature + validation + regression | 18/18 | ✅ |
| ↳ passed | | |

## Prompt

```text
This directory contains a small inventory package: `inventory.py` (class
Inventory) and `test_inventory.py` (existing, passing tests).

Add a NEW feature to the Inventory class:

    def remove_stock(self, sku: str, qty: int) -> None
        # decreases available qty by qty
        # raises ValueError when: sku unknown, qty <= 0, or qty > available

Requirements:
- Existing methods and their behavior must remain unchanged
- Existing tests must keep passing
- Add at least 3 new tests for remove_stock to test_inventory.py (append only)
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

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t02_remove_stock/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c03_feature/c03t02_remove_stock/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c03_feature/c03t02_remove_stock/TRACE.md) — 20/20

Task definition: [c03t02_remove_stock/TASK.md](../../../../../tasks/c03_feature/c03t02_remove_stock/TASK.md)
