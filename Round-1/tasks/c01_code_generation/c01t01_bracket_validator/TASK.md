# c01t01_bracket_validator — Bracket validator

**Round:** [Round-1](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Implement a bracket validator in the file `solution.py` in this directory.

Required API:
    def is_balanced(s: str) -> bool

Rules:
- It must handle three bracket types: (), [], {}
- Every opening bracket must be closed by the same type in LIFO order
- Non-bracket characters must be ignored
- An empty string is balanced
Return True when balanced, False otherwise. Use an explicit stack (no recursion
on each character). Add a brief docstring. Do not create any other files.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c01_code_generation/c01t01_bracket_validator/TRACE.md) |
