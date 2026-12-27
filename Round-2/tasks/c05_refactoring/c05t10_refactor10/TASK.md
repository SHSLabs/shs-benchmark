# c05t10_refactor10 — Refactor messy.py #10

**Round:** [Round-2](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor messy.py for readability (extract helper, comprehension, guard clauses) WITHOUT changing behavior of process(data). Keep function name process. Aim for <=12 non-empty lines.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- `golden/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t10_refactor10/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c05_refactoring/c05t10_refactor10/TRACE.md) |
