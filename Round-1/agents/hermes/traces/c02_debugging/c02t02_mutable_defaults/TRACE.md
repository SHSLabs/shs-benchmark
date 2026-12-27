# c02t02_mutable_defaults — Fix mutable default args

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 31.1s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T18:53:00.002979 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| cart.py exists | 2/2 | ✅ |
| public test suite passes | 14/14 | ✅ |
| ↳ passed | | |
| no mutable default arguments remain | 4/4 | ✅ |
| ↳ clean | | |

## Prompt

```text
`cart.py` has failing tests in `test_cart.py`. The root cause is the classic
Python pitfall involving default argument values that are mutable.

1. Run python -m pytest test_cart.py -q to see the failures
2. Fix the bug(s) in `cart.py` while keeping the exact same public API and
   call signatures (callers may pass an explicit list/dict, or nothing at all)
3. Make ALL tests pass. Do NOT modify test_cart.py, do not create new files.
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

- [SHS-Code](../../../../shs-code/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c02_debugging/c02t02_mutable_defaults/TRACE.md) — 20/20

Task definition: [c02t02_mutable_defaults/TASK.md](../../../../../tasks/c02_debugging/c02t02_mutable_defaults/TASK.md)
