# c03t04_temp_convert — Feature: c03t04_temp_convert

**Agent:** [Claude Code 2.1.355](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c03_feature](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 13.5s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-27T04:06:46.747132 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| imports | 4/4 | ✅ |
| f_to_c | 8/8 | ✅ |
| c_to_k | 8/8 | ✅ |

## Prompt

```text
File temp.py currently provides: c_to_f(c) exists.

Extend it: Add f_to_c(f) and c_to_k(c) (Kelvin = c+273.15), each rounded to 2 decimals.

Keep existing behavior working. Edit temp.py in place.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c03_feature/c03t04_temp_convert/TRACE.md) — 20/20

Task definition: [c03t04_temp_convert/TASK.md](../../../../../tasks/c03_feature/c03t04_temp_convert/TASK.md)
