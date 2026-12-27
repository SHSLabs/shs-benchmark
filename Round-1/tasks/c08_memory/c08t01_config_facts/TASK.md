# c08t01_config_facts — Retain project facts across turns

**Round:** [Round-1](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Hi! Quick context before we start working together on this project:

- The project codename is PURPLE-TIGER
- The service will run on port 8734
- We have decided to use the 'requests' library for all HTTP calls (not urllib)

Just acknowledge this for now - do not create any files yet.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t01_config_facts/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c08_memory/c08t01_config_facts/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c08_memory/c08t01_config_facts/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c08_memory/c08t01_config_facts/TRACE.md) |
