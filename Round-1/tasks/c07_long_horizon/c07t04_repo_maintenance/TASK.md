# c07t04_repo_maintenance — Repo maintenance batch

**Round:** [Round-1](../../../README.md) · **Category:** [c07_long_horizon — Long Horizon](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Do the entire maintenance task described in TASK.md in this directory (fix bugs, add feature + tests, update README, make at least 2 descriptive git commits; full test suite must pass at the end).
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c07_long_horizon/c07t04_repo_maintenance/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c07_long_horizon/c07t04_repo_maintenance/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c07_long_horizon/c07t04_repo_maintenance/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c07_long_horizon/c07t04_repo_maintenance/TRACE.md) |
