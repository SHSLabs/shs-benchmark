# c05t03_god_function — Split god function

**Round:** [Round-1](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor `report.py` in this directory. Read HINT.md first. `process_orders` is a god function: split it into at least 3 focused helper functions. Behavior must remain EXACTLY identical - hidden tests will check parsing, discounts, aggregation, rounding and the empty-input case. Keep process_orders as the public entry point.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t03_god_function/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c05_refactoring/c05t03_god_function/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c05_refactoring/c05t03_god_function/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c05_refactoring/c05t03_god_function/TRACE.md) |
