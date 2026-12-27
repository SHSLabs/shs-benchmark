# c03t09_logger_levels — Feature: c03t09_logger_levels

**Round:** [Round-2](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
File logger.py currently provides: class Logger: log(msg) appends to .messages.

Extend it: Add level methods info/warn/error(msg) appending 'INFO: msg' etc. to messages, and filter(level) returning only messages of that level (exact prefix, case-insensitive arg).

Keep existing behavior working. Edit logger.py in place.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t09_logger_levels/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c03_feature/c03t09_logger_levels/TRACE.md) |
