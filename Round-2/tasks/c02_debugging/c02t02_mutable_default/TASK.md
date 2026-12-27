# c02t02_mutable_default — Fix bug: add_item

**Round:** [Round-2](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
The file buggy.py has a bug. Fix it in place so this spec holds:

add_item(x) returns a NEW list each call containing x plus previous items passed in the same call sequence must NOT leak between independent calls: add_item(1)==[1] and a later add_item(2)==[2]. Optional second arg lst appends to it.

Keep the same function name and signature.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t02_mutable_default/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c02_debugging/c02t02_mutable_default/TRACE.md) |
