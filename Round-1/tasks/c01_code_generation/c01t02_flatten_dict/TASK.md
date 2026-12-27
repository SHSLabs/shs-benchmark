# c01t02_flatten_dict — Nested dict flattener

**Round:** [Round-1](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c01_code_generation/c01t02_flatten_dict/TRACE.md) |
