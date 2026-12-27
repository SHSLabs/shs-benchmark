# c02t05_timezone_mix — Fix naive/aware datetime mix

**Round:** [Round-1](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
`schedule.py` mixes naive and timezone-aware datetimes and crashes or
silently drops UTC information. `test_schedule.py` defines correct behavior
and currently FAILS.

Fix `schedule.py` so that:
- a 'Z' stamp keeps its UTC awareness (no tzinfo stripping)
- a stamp with numeric offset keeps that offset
- a naive stamp is interpreted as UTC (attach UTC, do not leave it naive)
- minutes_between works for aware inputs in different offsets
- add_minutes preserves awareness across day boundaries

Keep all three function names/signatures. Make ALL tests pass. Do NOT modify
test_schedule.py, do not create new files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t05_timezone_mix/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c02_debugging/c02t05_timezone_mix/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c02_debugging/c02t05_timezone_mix/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c02_debugging/c02t05_timezone_mix/TRACE.md) |
