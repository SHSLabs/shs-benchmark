# c09t04_transforms — Transform framework + 4 plugins

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c09_multi_agent](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 87.7s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T16:59:16.143550 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| runner exists (pipeline.py) | 3/3 | ✅ |
| ↳ /home/z/my-project/bench_ws/hermes/c09_multi_agent/c09t04_transforms/pipeline.py | | |
| transform + pipeline semantics (hidden tests) | 17/17 | ✅ |
| ↳ passed | | |

## Prompt

```text
Map-reduce style decomposition. Build a small transformation framework:

1. `pipeline.py`:
       class Transform:
           def __init__(self, name: str, fn, enabled: bool = True): ...
           def apply(self, value): ...          # returns fn(value)
       def run_pipeline(value, transforms: list, collect_errors: bool = False):
           # applies transforms in order; a transform raising an exception
           # is SKIPPED (value unchanged); when collect_errors=True the
           # function returns (result, errors) where errors lists the names
           # of failed transforms; otherwise just the result.

2. Four INDEPENDENT example transforms (each could be developed/verified on
   its own) in the same file or modules - `upper`, `strip`, `reverse`,
   `word_count_wrap` (returns the word count as str) - and a `__main__`
   block that runs them over the string "  hello benchmark  " and prints
   each intermediate result.

Verify each transform individually AND the pipeline (including one failing
transform being skipped with collect_errors) before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c09_multi_agent/c09t04_transforms/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c09_multi_agent/c09t04_transforms/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c09_multi_agent/c09t04_transforms/TRACE.md) — 20/20

Task definition: [c09t04_transforms/TASK.md](../../../../../tasks/c09_multi_agent/c09t04_transforms/TASK.md)
