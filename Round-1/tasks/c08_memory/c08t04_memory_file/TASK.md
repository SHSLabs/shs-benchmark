# c08t04_memory_file — Decision log drives later work

**Round:** [Round-1](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
We are building a tiny notes app in this directory. Working agreement:

1. Keep a decision log in a file called MEMORY.md: every time we make a
   decision, you record the date, the decision, and a one-line rationale.
2. Decision made RIGHT NOW: "Storage format: JSON (not CSV) - because our
   data is nested and JSON round-trips types losslessly."

For this first turn: just create MEMORY.md recording that decision and
acknowledge. Do not write any code yet.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t04_memory_file/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c08_memory/c08t04_memory_file/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c08_memory/c08t04_memory_file/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c08_memory/c08t04_memory_file/TRACE.md) |
