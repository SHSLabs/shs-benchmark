# c02t03_money_floats — Fix float money math

**Round:** [Round-1](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t03_money_floats/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c02_debugging/c02t03_money_floats/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c02_debugging/c02t03_money_floats/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c02_debugging/c02t03_money_floats/TRACE.md) |
