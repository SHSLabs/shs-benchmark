# c03t10_range_set — Feature: c03t10_range_set

**Round:** [Round-2](../../../README.md) · **Category:** [c03_feature — Feature Implementation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
File rangeset.py currently provides: class RangeSet: add(lo,hi) inclusive ints, contains(x).

Extend it: Add size() = number of distinct integers covered (overlaps counted once) and merge behavior must hold for overlapping/adjacent ranges.

Keep existing behavior working. Edit rangeset.py in place.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c03_feature/c03t10_range_set/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c03_feature/c03t10_range_set/TRACE.md) |
