# c04t01_test_calc — Write tests for calc.py

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 149.9s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:09:57.450927 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| test_file_exists | 4/4 | ✅ |
| tests_pass | 8/8 | ✅ |
| coverage | 8/8 | ✅ |

## Prompt

```text
Write a pytest test file test_calc.py covering every public function/class in calc.py (add, sub, mul, div), including edge cases. Tests must pass against the given calc.py. Do not modify calc.py.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c04_testing_qa/c04t01_test_calc/TRACE.md) — 20/20

Task definition: [c04t01_test_calc/TASK.md](../../../../../tasks/c04_testing_qa/c04t01_test_calc/TASK.md)
