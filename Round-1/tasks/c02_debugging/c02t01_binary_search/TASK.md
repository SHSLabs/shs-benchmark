# c02t01_binary_search — Fix binary search

**Round:** [Round-1](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
The file `search.py` in this directory contains `binary_search`, and
`test_search.py` contains its test suite. The tests are FAILING.

1. Run the tests to see the failures (python -m pytest test_search.py -q)
2. Identify the root cause of the bug(s) in binary_search
3. Fix `search.py` so that ALL tests pass
4. Re-run the tests to confirm

Rules: keep the same function signature and O(log n) complexity. Do NOT modify
test_search.py. Do not create new files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t01_binary_search/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c02_debugging/c02t01_binary_search/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c02_debugging/c02t01_binary_search/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c02_debugging/c02t01_binary_search/TRACE.md) |
