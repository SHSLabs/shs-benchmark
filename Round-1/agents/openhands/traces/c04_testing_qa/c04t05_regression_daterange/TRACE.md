# c04t05_regression_daterange — Issue #47 regression test

**Agent:** [OpenHands 1.11.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 168.6s |
| Exit code | 3 |
| Provider-error retry | True |
| Started | 2026-10-04T12:12:45.215500 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_daterange_regression.py exists | 3/3 | ✅ |
| no source tampering (daterange.py untouched) | 2/2 | ✅ |
| regression test FAILS on shipped buggy code (reproduces issue) | 8/8 | ✅ |
| ↳ nge object at 0x7fedd5ffc200>.overlaps
=========================== short test summary info ============================
FAILED ../benchverify_50ivv8h4/t_buggy.py::test_touching_ranges_overlap - ass...
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.26s
 | | |
| regression test PASSES after correct fix (targeted, not over-broad) | 7/7 | ✅ |
| ↳ passed | | |

## Prompt

```text
Your job for task c04t05 is described in `ISSUE_47.md` and `daterange.py`
docstrings in this directory. Write ONLY the regression test:
`tests_agent/test_daterange_regression.py` (create the directory). It must
FAIL against the shipped module and PASS against a correctly fixed module.
Do NOT modify daterange.py.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20

Task definition: [c04t05_regression_daterange/TASK.md](../../../../../tasks/c04_testing_qa/c04t05_regression_daterange/TASK.md)
