# c04t02_stats_qa — Stats QA suite

**Round:** [Round-1](../../../README.md) · **Category:** [c04_testing_qa — Testing / QA](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Your job for tasks c04t02 is described in `SPEC.md` in this directory.
The module `stats.py` is shipped WITH defects (its docstring marks them only
as hints — do not trust the hints blindly, test the SPEC).
Write your pytest suite in `tests_agent/test_stats.py` (create the
`tests_agent` directory). The suite must FAIL against the shipped module and
PASS against a correct implementation of the spec. Do NOT modify stats.py.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) |
| OpenHands 1.11.0 | 14/20 | [TRACE.md](../../../agents/openhands/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) |
