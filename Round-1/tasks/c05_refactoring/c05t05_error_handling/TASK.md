# c05t05_error_handling — Type exception handling

**Round:** [Round-1](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor `loader.py` in this directory. Read HINT.md first. Replace every bare `except:` with precise typed exception handling per the required behavior. All other behavior must stay the same. Verify with quick tests before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t05_error_handling/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c05_refactoring/c05t05_error_handling/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c05_refactoring/c05t05_error_handling/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c05_refactoring/c05t05_error_handling/TRACE.md) |
