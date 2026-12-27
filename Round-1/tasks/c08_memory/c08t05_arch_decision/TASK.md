# c08t05_arch_decision — Architecture decision retention + QA

**Round:** [Round-1](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Architecture decision for our project (record this, we will build on it
in a later step):

We will use SQLite (stdlib sqlite3) as the storage engine - NOT Postgres,
NOT MongoDB. Rationale: the app must run fully local-first on a laptop with
zero external services; SQLite is embedded, file-based, and needs no server.

Please acknowledge this decision. Do not create any files yet.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t05_arch_decision/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c08_memory/c08t05_arch_decision/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c08_memory/c08t05_arch_decision/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c08_memory/c08t05_arch_decision/TRACE.md) |
