# c01t03_lru_cache — LRU cache class

**Round:** [Round-1](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Design and implement an LRU Cache in `lru_cache.py` in this directory.

Required API:
    class LRUCache:
        def __init__(self, capacity: int)   # capacity >= 1
        def get(self, key) -> any           # returns -1 when key is absent
        def put(self, key, value) -> None

Semantics:
- Both get and put must run in O(1) average time
- get/put count as "use"; when capacity is exceeded, evict the LEAST recently used entry
- put on an existing key updates the value AND its recency

You may use collections.OrderedDict or build your own doubly linked list + hash
map. Add docstrings. Do not create other files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) |
