# c05t01_dedupe — Extract duplicated pricing logic

**Round:** [Round-1](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor `pricing.py` in this directory. Read HINT.md first.
Goal: remove the duplicated rounding/tax logic by extracting helper function(s) and reusing them from both public functions. Behavior must stay EXACTLY identical (same rounding, same results). Keep the public API unchanged. Verify with a few examples before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t01_dedupe/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c05_refactoring/c05t01_dedupe/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c05_refactoring/c05t01_dedupe/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c05_refactoring/c05t01_dedupe/TRACE.md) |
