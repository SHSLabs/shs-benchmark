# c08t03_resume_reuse — Extend earlier function, reuse it

**Round:** [Round-1](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Implement `phone.py` in this directory with ONE function:

    def normalize_phone(p: str) -> str
        # strips everything except digits; returns "" for no digits at all
        # examples: "+1 (555) 123-4567" -> "15551234567"; "abc" -> ""

Include 2-3 quick self-checks (in comments or a __main__ block). Do not
create other files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t03_resume_reuse/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c08_memory/c08t03_resume_reuse/TRACE.md) |
| OpenCode 1.18.34 | 16/20 | [TRACE.md](../../../agents/opencode/traces/c08_memory/c08t03_resume_reuse/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c08_memory/c08t03_resume_reuse/TRACE.md) |
