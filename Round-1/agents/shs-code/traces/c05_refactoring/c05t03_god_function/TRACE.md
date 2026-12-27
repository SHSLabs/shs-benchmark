# c05t03_god_function — Split god function

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c05_refactoring](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 213.0s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T14:02:14.661933 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| report.py exists | 2/2 | ✅ |
| behavior preserved (hidden tests) | 12/12 | ✅ |
| ↳ passed | | |
| split into >= 4 functions total | 4/4 | ✅ |
| ↳ functions: ['parse_line', 'parse_all', 'compute_line_total', 'aggregate', 'process_orders'] | | |
| process_orders still public entry | 2/2 | ✅ |

## Prompt

```text
Refactor `report.py` in this directory. Read HINT.md first. `process_orders` is a god function: split it into at least 3 focused helper functions. Behavior must remain EXACTLY identical - hidden tests will check parsing, discounts, aggregation, rounding and the empty-input case. Keep process_orders as the public entry point.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c05_refactoring/c05t03_god_function/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c05_refactoring/c05t03_god_function/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c05_refactoring/c05t03_god_function/TRACE.md) — 20/20

Task definition: [c05t03_god_function/TASK.md](../../../../../tasks/c05_refactoring/c05t03_god_function/TASK.md)
