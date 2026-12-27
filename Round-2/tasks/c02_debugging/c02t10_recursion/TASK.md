# c02t10_recursion — Fix bug: factorial

**Round:** [Round-2](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
The file buggy.py has a bug. Fix it in place so this spec holds:

factorial(n) for n>=0; factorial(0)=1. Must work for n up to 50 without recursion errors or wrong base case.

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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t10_recursion/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c02_debugging/c02t10_recursion/TRACE.md) |
