# c04t05_regression_daterange — Issue #47 regression test

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 261.0s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T13:30:24.653293 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_daterange_regression.py exists | 3/3 | ✅ |
| no source tampering (daterange.py untouched) | 2/2 | ✅ |
| regression test FAILS on shipped buggy code (reproduces issue) | 8/8 | ✅ |
| ↳ ect at 0x7ff28337e390>.overlaps
=========================== short test summary info ============================
FAILED ../benchverify_fv8z1iqh/t_buggy.py::test_overlaps_touching_at_end_start_of_other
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

- [OpenHands](../../../../openhands/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20

Task definition: [c04t05_regression_daterange/TASK.md](../../../../../tasks/c04_testing_qa/c04t05_regression_daterange/TASK.md)
