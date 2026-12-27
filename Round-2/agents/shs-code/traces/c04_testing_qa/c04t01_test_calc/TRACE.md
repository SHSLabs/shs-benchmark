# c04t01_test_calc — Write tests for calc.py

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 242.7s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T00:59:00.304852 |
| Re-verified | {'at': '2026-12-27T01:42:06.411362+00:00', 'reason': 'JD-approved c04 verifier fix 2026-12-27: real pytest run; old verifier lacked pytest and ignored class-based tests', 'original_points': 12, 'original_passed': False} |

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

- [Claude Code](../../../../claude-code/traces/c04_testing_qa/c04t01_test_calc/TRACE.md) — 20/20

Task definition: [c04t01_test_calc/TASK.md](../../../../../tasks/c04_testing_qa/c04t01_test_calc/TASK.md)
