# c04t04_test_validate — Write tests for validate.py

**Round:** [Round-2](../../../README.md) · **Category:** [c04_testing_qa — Testing / QA](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Write a pytest test file test_validate.py covering every public function/class in validate.py (is_email, is_adult), including edge cases. Tests must pass against the given validate.py. Do not modify validate.py.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c04_testing_qa/c04t04_test_validate/TRACE.md) |
| Claude Code 2.1.355 | 12/20 | [TRACE.md](../../../agents/claude-code/traces/c04_testing_qa/c04t04_test_validate/TRACE.md) |
