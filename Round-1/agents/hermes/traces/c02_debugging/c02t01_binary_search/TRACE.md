# c02t01_binary_search — Fix binary search

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 36.2s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T18:52:19.442530 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| search.py exists | 2/2 | ✅ |
| public test suite passes | 12/12 | ✅ |
| ↳ passed | | |
| extra edge cases (even length, empty, duplicates) | 6/6 | ✅ |
| ↳ passed | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`result_provider_failed.json`](result_provider_failed.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c02_debugging/c02t01_binary_search/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c02_debugging/c02t01_binary_search/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c02_debugging/c02t01_binary_search/TRACE.md) — 20/20

Task definition: [c02t01_binary_search/TASK.md](../../../../../tasks/c02_debugging/c02t01_binary_search/TASK.md)
