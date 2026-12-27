# c04t09_test_convert — Write tests for convert.py

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ⚠️ **12/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 86.0s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:48:08.744180 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| test_file_exists | 4/4 | ✅ |
| tests_pass | 0/8 | ❌ |
| coverage | 8/8 | ✅ |

## Prompt

```text
Write a pytest test file test_convert.py covering every public function/class in convert.py (km_to_miles, kg_to_lb), including edge cases. Tests must pass against the given convert.py. Do not modify convert.py.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c04_testing_qa/c04t09_test_convert/TRACE.md) — 20/20

Task definition: [c04t09_test_convert/TASK.md](../../../../../tasks/c04_testing_qa/c04t09_test_convert/TASK.md)
