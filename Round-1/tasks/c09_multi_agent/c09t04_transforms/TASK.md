# c09t04_transforms — Transform framework + 4 plugins

**Round:** [Round-1](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t04_transforms/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c09_multi_agent/c09t04_transforms/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c09_multi_agent/c09t04_transforms/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c09_multi_agent/c09t04_transforms/TRACE.md) |
