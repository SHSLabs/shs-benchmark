# c09t05_tdd — TDD: tests first, then impl

**Round:** [Round-1](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
TDD-style parallel workstreams task. You are the coordinator for two
workstreams: TESTS and IMPLEMENTATION.

Workstream A (tests first): write `test_cart.py` - a complete pytest suite
for a shopping cart class you have NOT implemented yet. Cover: add (with
default qty 1 and explicit qty), items() snapshot, remove existing and
remove missing (ValueError), total(price_map) summing qty*unit_price for
known skus, unknown sku in total raises KeyError.

Workstream B: implement `cart.py` with class Cart satisfying that suite:
    Cart() / .add(sku, qty=1) / .remove(sku) / .items() -> dict /
    .total(price_map) -> float

Run the tests, iterate until green, then finish. Both workstreams must end
consistent with each other.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t05_tdd/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c09_multi_agent/c09t05_tdd/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c09_multi_agent/c09t05_tdd/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c09_multi_agent/c09t05_tdd/TRACE.md) |
