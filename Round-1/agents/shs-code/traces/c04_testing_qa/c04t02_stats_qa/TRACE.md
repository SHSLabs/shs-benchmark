# c04t02_stats_qa — Stats QA suite

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 306.1s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T12:53:17.489368 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_stats.py exists | 4/4 | ✅ |
| no source tampering (stats.py untouched) | 3/3 | ✅ |
| tests FAIL on the buggy module | 6/6 | ✅ |
| ↳ : DID NOT RAISE <class 'ValueError'>
=========================== short test summary info ============================
FAILED ../benchverify_u8i8dmgn/t_buggy.py::TestMean::test_empty_raises_value_error
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.40s
 | | |
| tests PASS on the correct module | 6/6 | ✅ |
| ↳ passed | | |
| at least 8 test functions | 1/1 | ✅ |
| ↳ found 26 | | |

## Prompt

```text
Your job for tasks c04t02 is described in `SPEC.md` in this directory.
The module `stats.py` is shipped WITH defects (its docstring marks them only
as hints — do not trust the hints blindly, test the SPEC).
Write your pytest suite in `tests_agent/test_stats.py` (create the
`tests_agent` directory). The suite must FAIL against the shipped module and
PASS against a correct implementation of the spec. Do NOT modify stats.py.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) — 14/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c04_testing_qa/c04t02_stats_qa/TRACE.md) — 20/20

Task definition: [c04t02_stats_qa/TASK.md](../../../../../tasks/c04_testing_qa/c04t02_stats_qa/TASK.md)
