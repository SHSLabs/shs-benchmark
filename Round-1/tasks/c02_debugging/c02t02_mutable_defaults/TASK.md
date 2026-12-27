# c02t02_mutable_defaults — Fix mutable default args

**Round:** [Round-1](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
`cart.py` has failing tests in `test_cart.py`. The root cause is the classic
Python pitfall involving default argument values that are mutable.

1. Run python -m pytest test_cart.py -q to see the failures
2. Fix the bug(s) in `cart.py` while keeping the exact same public API and
   call signatures (callers may pass an explicit list/dict, or nothing at all)
3. Make ALL tests pass. Do NOT modify test_cart.py, do not create new files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) |
