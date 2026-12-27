# c03t01_search — Inventory search feature

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 32.6s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T14:41:08.031162 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| inventory.py still exists (behavior preserved) | 2/2 | ✅ |
| search() feature + regression tests | 18/18 | ✅ |
| ↳ passed | | |

## Prompt

```text
This directory contains a small inventory package: `inventory.py` (class
Inventory) and `test_inventory.py` (existing, passing tests).

Add a NEW feature to the Inventory class:

    def search(self, keyword: str) -> list
        # returns all items whose name contains keyword, case-insensitive,
        # in the same sorted-by-name order as list_items()

Requirements:
- Existing methods and their behavior must remain unchanged
- Existing tests must keep passing
- Add at least 2 new tests for search() to test_inventory.py (append, do not
  remove anything)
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

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t01_search/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c03_feature/c03t01_search/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c03_feature/c03t01_search/TRACE.md) — 20/20

Task definition: [c03t01_search/TASK.md](../../../../../tasks/c03_feature/c03t01_search/TASK.md)
