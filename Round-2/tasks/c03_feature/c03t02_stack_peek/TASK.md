# c03t02_stack_peek — Feature: c03t02_stack_peek

**Round:** [Round-2](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
File stack.py currently provides: class Stack: push(x), pop(), is_empty().

Extend it: Add peek() returning top item without removing (None if empty) and size() returning count.

Keep existing behavior working. Edit stack.py in place.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t02_stack_peek/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c03_feature/c03t02_stack_peek/TRACE.md) |
