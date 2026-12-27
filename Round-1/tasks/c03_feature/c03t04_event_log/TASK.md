# c03t04_event_log — Inventory event log

**Round:** [Round-1](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
This directory contains a small inventory package: `inventory.py` (class
Inventory) and `test_inventory.py` (existing, passing tests).

Add a NEW feature to the Inventory class:

an append-only event log that is updated automatically:
    def get_events(self) -> list
        # chronological list of events; every add_item and every
        # remove_stock call appends one event containing at minimum:
        # an ISO-8601 timestamp, the action ("add"/"remove"), the sku

Requirements:
- Existing methods and their behavior must remain unchanged
  (implement remove_stock as well if you add event tracking that needs it:
   remove_stock(sku, qty) decreases qty, raising ValueError on unknown sku,
   qty <= 0, or qty > available)
- Existing tests must keep passing
- Add at least 3 new tests for the event log to test_inventory.py (append only)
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t04_event_log/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c03_feature/c03t04_event_log/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c03_feature/c03t04_event_log/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c03_feature/c03t04_event_log/TRACE.md) |
