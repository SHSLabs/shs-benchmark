# c01t02_flatten_dict — Nested dict flattener

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 131.7s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T10:40:49.766653 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| flatten.py exists | 2/2 | ✅ |
| hidden pytest suite | 18/18 | ✅ |
| ↳ all hidden tests passed | | |

## Prompt

```text
Implement a dictionary flattener in `flatten.py` in this directory.

Required API:
    def flatten(obj: dict, sep: str = ".") -> dict

Rules:
- Nested dicts are flattened by joining keys with `sep` (e.g. {"a": {"b": 1}} -> {"a.b": 1})
- Lists inside are indexed by position (e.g. {"a": [10]} -> {"a.0": 10})
- Empty dicts/lists are kept as leaf values under their key
- Non-dict/list scalars (str, int, float, bool, None) are leaf values
- The input object must not be mutated
Include a docstring. Do not create other files.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) — 20/20

Task definition: [c01t02_flatten_dict/TASK.md](../../../../../tasks/c01_code_generation/c01t02_flatten_dict/TASK.md)
