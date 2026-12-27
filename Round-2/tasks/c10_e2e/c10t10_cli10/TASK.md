# c10t10_cli10 — CLI calculator #10

**Round:** [Round-2](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Create app.py: a CLI taking numbers as positional args, --op {sum,avg,max,min} (default sum), and --json flag. Normal output prints just the result value. With --json prints {"op": <op>, "result": <value>}. With no numbers: print 'no numbers' to stderr and exit code 2. Must work as: python3 app.py --op avg --json 2 4
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `golden/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t10_cli10/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c10_e2e/c10t10_cli10/TRACE.md) |
