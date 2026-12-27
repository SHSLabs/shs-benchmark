# c08t06_codeword — Remember foxtrot-8

**Round:** [Round-2](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Remember this codeword for the next message: foxtrot-8. Reply with just 'noted' and do not create any files yet.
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
| SHS-Code v4.4.1 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t06_codeword/TRACE.md) |
| Claude Code 2.1.355 | 20/20 | [TRACE.md](../../../agents/claude-code/traces/c08_memory/c08t06_codeword/TRACE.md) |
