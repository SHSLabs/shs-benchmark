# c06t01_commit_file — Git: Add hello

**Round:** [Round-2](../../../README.md) · **Category:** [c06_git_engineering — Git Engineering](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
This directory is a git repository. Create file hello.txt containing exactly 'hello shs\n' and commit it with message 'Add hello'. Leave the working tree clean (everything committed). Configure git user if needed.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c06_git_engineering/c06t01_commit_file/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c06_git_engineering/c06t01_commit_file/TRACE.md) |
