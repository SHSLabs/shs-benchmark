# c03t01_search — Inventory search feature

**Round:** [Round-1](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t01_search/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c03_feature/c03t01_search/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c03_feature/c03t01_search/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c03_feature/c03t01_search/TRACE.md) |
