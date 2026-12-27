# c07t02_site_generator — Static site generator

**Round:** [Round-1](../../../README.md) · **Category:** [c07_long_horizon — Long Horizon](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Build the static site generator described in TASK.md in this directory. Plan, implement, RUN the generator, and verify the produced HTML before finishing. Keep docs/ untouched.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) |
