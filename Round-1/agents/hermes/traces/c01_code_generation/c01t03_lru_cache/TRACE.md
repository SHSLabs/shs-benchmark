# c01t03_lru_cache — LRU cache class

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 45.3s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T18:51:32.010122 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| lru_cache.py found | 2/2 | ✅ |
| hidden pytest suite (behavior) | 14/14 | ✅ |
| ↳ passed | | |
| O(1) structure (hash map + doubly linked list or OrderedDict) | 4/4 | ✅ |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`result_provider_failed.json`](result_provider_failed.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t03_lru_cache/TRACE.md) — 20/20

Task definition: [c01t03_lru_cache/TASK.md](../../../../../tasks/c01_code_generation/c01t03_lru_cache/TASK.md)
