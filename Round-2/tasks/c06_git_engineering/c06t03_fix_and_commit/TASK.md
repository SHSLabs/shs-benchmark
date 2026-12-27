# c06t03_fix_and_commit — Git: Fix greet

**Round:** [Round-2](../../../README.md) · **Category:** [c06_git_engineering — Git Engineering](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
This directory is a git repository. Fix bug in app.py so greet() returns 'hi' (currently returns 'bye'), commit with message 'Fix greet'. Leave the working tree clean (everything committed). Configure git user if needed.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c06_git_engineering/c06t03_fix_and_commit/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c06_git_engineering/c06t03_fix_and_commit/TRACE.md) |
