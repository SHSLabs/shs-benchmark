# c04t04_jsonutils_qa — JSON utils QA suite

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 420.1s |
| Exit code | 124 |
| Provider-error retry | True |
| Started | 2026-10-04T19:01:16.799806 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_jsonutils.py exists | 4/4 | ✅ |
| no source tampering (jsonutils.py untouched) | 3/3 | ✅ |
| tests FAIL on the buggy module | 6/6 | ✅ |
| ↳ ========================= short test summary info ============================
FAILED ../benchverify_2y6ra_pl/t_buggy.py::TestSafeGet::test_non_numeric_index_on_list_returns_default_no_throw
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 6 passed in 0.31s
 | | |
| tests PASS on the correct module | 6/6 | ✅ |
| ↳ passed | | |
| at least 8 test functions | 1/1 | ✅ |
| ↳ found 31 | | |

## Prompt

```text
Your job for task c04t04 is described in `SPEC.md` in this directory.
The module `jsonutils.py` is shipped WITH defects.
Write your pytest suite in `tests_agent/test_jsonutils.py` (create the
`tests_agent` directory). The suite must FAIL against the shipped module and
PASS against a correct implementation of the spec. Do NOT modify jsonutils.py.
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

- [SHS-Code](../../../../shs-code/traces/c04_testing_qa/c04t04_jsonutils_qa/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c04_testing_qa/c04t04_jsonutils_qa/TRACE.md) — 14/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t04_jsonutils_qa/TRACE.md) — 14/20

Task definition: [c04t04_jsonutils_qa/TASK.md](../../../../../tasks/c04_testing_qa/c04t04_jsonutils_qa/TASK.md)
