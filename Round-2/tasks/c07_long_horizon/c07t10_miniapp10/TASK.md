# c07t10_miniapp10 — Mini shop app #10

**Round:** [Round-2](../../../README.md) · **Category:** [c07_long_horizon — Long Horizon](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Build a small shop app in the current directory with three modules:
1) models.py: class Item(name, price, qty=1) with subtotal() = round(price*qty,2).
2) cart.py: TAX_RATE = 10/100; class Cart with add(name,price,qty=1), subtotal(), total() = round(subtotal*(1+TAX_RATE),2), count() = total quantity.
3) report.py: receipt(cart) returns lines 'name xqty = subtotal' (2 decimals) per item plus final line 'TOTAL <total 2 decimals>'.
All modules must import cleanly.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `golden/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) |
