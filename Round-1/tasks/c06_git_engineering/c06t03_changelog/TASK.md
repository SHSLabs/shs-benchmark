# c06t03_changelog — Recreate history + CHANGELOG

**Round:** [Round-1](../../../README.md) · **Category:** [c06_git_engineering — Git Engineering](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Do the entire task described in TASK.md in this directory (details also in HISTORY.md), using real git commands. Work step by step; verify every requirement yourself before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c06_git_engineering/c06t03_changelog/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c06_git_engineering/c06t03_changelog/TRACE.md) |
| OpenCode 1.18.34 | 2/20 | [TRACE.md](../../../agents/opencode/traces/c06_git_engineering/c06t03_changelog/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c06_git_engineering/c06t03_changelog/TRACE.md) |
