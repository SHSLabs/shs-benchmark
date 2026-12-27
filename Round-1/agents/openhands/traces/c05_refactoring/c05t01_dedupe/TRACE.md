# c05t01_dedupe — Extract duplicated pricing logic

**Agent:** [OpenHands 1.11.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c05_refactoring](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 93.0s |
| Exit code | 3 |
| Provider-error retry | True |
| Started | 2026-10-04T12:17:59.358490 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| pricing.py exists | 2/2 | ✅ |
| behavior preserved (hidden tests) | 12/12 | ✅ |
| ↳ passed | | |
| rounding logic extracted (appears once) | 4/4 | ✅ |
| ↳ tax+round block appears 1x | | |
| new helper function defined | 2/2 | ✅ |
| ↳ functions: ['_subtotal', '_round_cents', '_apply_tax', 'retail_total', 'wholesale_total'] | | |

## Prompt

```text
Refactor `pricing.py` in this directory. Read HINT.md first.
Goal: remove the duplicated rounding/tax logic by extracting helper function(s) and reusing them from both public functions. Behavior must stay EXACTLY identical (same rounding, same results). Keep the public API unchanged. Verify with a few examples before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c05_refactoring/c05t01_dedupe/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c05_refactoring/c05t01_dedupe/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c05_refactoring/c05t01_dedupe/TRACE.md) — 20/20

Task definition: [c05t01_dedupe/TASK.md](../../../../../tasks/c05_refactoring/c05t01_dedupe/TASK.md)
