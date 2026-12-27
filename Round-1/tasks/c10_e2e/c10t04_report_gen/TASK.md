# c10t04_report_gen — Report generator from CSV

**Round:** [Round-1](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Do the entire task described in TASK.md in this directory: build generate_report.py, RUN it to produce report.txt, verify the numbers by hand (expected total = 3*25 + 10*4.5 + 2*4.5 + 5*12 + 1*25 + 4*12 + 6*4.5 + 2*12), keep data/orders.csv untouched.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t04_report_gen/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c10_e2e/c10t04_report_gen/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c10_e2e/c10t04_report_gen/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c10_e2e/c10t04_report_gen/TRACE.md) |
