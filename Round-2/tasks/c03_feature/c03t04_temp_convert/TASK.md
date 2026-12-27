# c03t04_temp_convert — Feature: c03t04_temp_convert

**Round:** [Round-2](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
File temp.py currently provides: c_to_f(c) exists.

Extend it: Add f_to_c(f) and c_to_k(c) (Kelvin = c+273.15), each rounded to 2 decimals.

Keep existing behavior working. Edit temp.py in place.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t04_temp_convert/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c03_feature/c03t04_temp_convert/TRACE.md) |
