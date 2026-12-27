# c01t01_slugify — Implement slugify(text)

**Agent:** [SHS-Code v4.4.1](../../../README.md) · **Round:** [Round-2](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | qwen/qwen4-35b-a3b |
| Duration | 247.1s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-12-26T23:13:16.386872 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| exists | 4/4 | ✅ |
| case1 | 4/4 | ✅ |
| case2 | 4/4 | ✅ |
| case3 | 4/4 | ✅ |
| case4 | 4/4 | ✅ |

## Prompt

```text
Create solution.py in the current directory implementing exactly:

slugify(text)

Convert text to a URL slug: lowercase, replace any run of non-alphanumeric characters with a single '-', strip leading/trailing '-'. Empty or symbol-only input returns ''.

Only solution.py is needed. Make sure it imports cleanly with no side effects.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [Claude Code](../../../../claude-code/traces/c01_code_generation/c01t01_slugify/TRACE.md) — 20/20

Task definition: [c01t01_slugify/TASK.md](../../../../../tasks/c01_code_generation/c01t01_slugify/TASK.md)
