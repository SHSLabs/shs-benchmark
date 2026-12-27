# c05t02_globals_to_class — Replace globals with a class

**Round:** [Round-1](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor `sessions.py` in this directory. Read HINT.md first. Convert the module-level global state into a `SessionStore` class with the same operations (create, close, active_count; constructor starts empty). Module functions must no longer use `global`. Behavior of the operations must remain identical. Verify with quick tests across at least two store instances before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t02_globals_to_class/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c05_refactoring/c05t02_globals_to_class/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c05_refactoring/c05t02_globals_to_class/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c05_refactoring/c05t02_globals_to_class/TRACE.md) |
