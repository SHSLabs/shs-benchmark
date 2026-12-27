# c04t05_regression_daterange — Issue #47 regression test

**Round:** [Round-1](../../../README.md) · **Category:** [c04_testing_qa — Testing / QA](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Your job for task c04t05 is described in `ISSUE_47.md` and `daterange.py`
docstrings in this directory. Write ONLY the regression test:
`tests_agent/test_daterange_regression.py` (create the directory). It must
FAIL against the shipped module and PASS against a correctly fixed module.
Do NOT modify daterange.py.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- [`reference_buggy.py`](reference_buggy.py)
- [`reference_fixed.py`](reference_fixed.py)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) |
