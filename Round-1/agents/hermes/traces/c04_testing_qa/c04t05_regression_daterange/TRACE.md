# c04t05_regression_daterange — Issue #47 regression test

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 81.3s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T15:09:36.471462 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_daterange_regression.py exists | 3/3 | ✅ |
| no source tampering (daterange.py untouched) | 2/2 | ✅ |
| regression test FAILS on shipped buggy code (reproduces issue) | 8/8 | ✅ |
| ↳ fd8c4e413d0>.overlaps
=========================== short test summary info ============================
FAILED ../benchverify_5d2e194x/t_buggy.py::test_touching_ranges_share_boundary_day_issue_47_repro
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.29s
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
- [OpenHands](../../../../openhands/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t05_regression_daterange/TRACE.md) — 20/20

Task definition: [c04t05_regression_daterange/TASK.md](../../../../../tasks/c04_testing_qa/c04t05_regression_daterange/TASK.md)
