# c04t06_test_dates — Write tests for dateutil.py

**Round:** [Round-2](../../../README.md) · **Category:** [c04_testing_qa — Testing / QA](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Write a pytest test file test_dateutil.py covering every public function/class in dateutil.py (is_leap, days_in_feb), including edge cases. Tests must pass against the given dateutil.py. Do not modify dateutil.py.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c04_testing_qa/c04t06_test_dates/TRACE.md) |
| Claude Code 2.1.355 | 12/20 | [TRACE.md](../../../agents/claude-code/traces/c04_testing_qa/c04t06_test_dates/TRACE.md) |
