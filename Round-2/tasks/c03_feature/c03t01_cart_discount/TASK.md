# c03t01_cart_discount — Feature: c03t01_cart_discount

**Round:** [Round-2](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
File cart.py currently provides: class Cart: add(price), total().

Extend it: Add method apply_discount(percent) that reduces the total by percent (0-100) for subsequent total() calls; multiple discounts stack multiplicatively. Invalid percent raises ValueError.

Keep existing behavior working. Edit cart.py in place.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- `golden/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) |
