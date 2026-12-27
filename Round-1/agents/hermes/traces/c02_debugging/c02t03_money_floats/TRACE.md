# c02t03_money_floats — Fix float money math

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 26.3s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T14:30:49.844726 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| money.py exists | 2/2 | ✅ |
| public test suite passes (exact cent arithmetic) | 14/14 | ✅ |
| ↳ passed | | |
| uses decimal or integer cents (no raw float math) | 2/2 | ✅ |
| format_usd still exists with same signature | 2/2 | ✅ |

## Prompt

```text
`money.py` handles currency amounts as floats and its tests in
`test_money.py` FAIL because binary floating point cannot represent decimal
cents exactly (0.1 + 0.2 != 0.3, etc).

Fix `money.py` so that:
- add_prices(0.1, 0.2) returns exactly 0.3
- total_price accumulates with exact cent precision (work in integer cents
  internally or use decimal.Decimal — both are acceptable)
- apply_tax rounds half-up to the cent: apply_tax(19.99, 0.0725) == 21.44
- format_usd keeps formatting with exactly two decimals

Keep every public function name/signature unchanged. Make ALL tests pass.
Do NOT modify test_money.py, do not create new files.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c02_debugging/c02t03_money_floats/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c02_debugging/c02t03_money_floats/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c02_debugging/c02t03_money_floats/TRACE.md) — 20/20

Task definition: [c02t03_money_floats/TASK.md](../../../../../tasks/c02_debugging/c02t03_money_floats/TASK.md)
