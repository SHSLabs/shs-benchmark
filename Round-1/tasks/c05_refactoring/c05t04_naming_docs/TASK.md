# c05t04_naming_docs — Rename + document

**Round:** [Round-1](../../../README.md) · **Category:** [c05_refactoring — Refactoring](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Refactor `taskrunner.py` in this directory. Read HINT.md first. Rename all cryptic identifiers (target public API: run_tasks(tasks, retries=3, backoff_seconds=0.5)) and add docstrings to every function. Behavior must remain identical: retries per task with backoff sleeps, stop on first success, per-task True/False result keyed by task id. Verify with quick tests before finishing.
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
| SHS-Code v4.4.0 | 10/20 | [TRACE.md](../../../agents/shs-code/traces/c05_refactoring/c05t04_naming_docs/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c05_refactoring/c05t04_naming_docs/TRACE.md) |
| OpenCode 1.18.34 | 10/20 | [TRACE.md](../../../agents/opencode/traces/c05_refactoring/c05t04_naming_docs/TRACE.md) |
| Hermes Agent git.8b66a51 | 10/20 | [TRACE.md](../../../agents/hermes/traces/c05_refactoring/c05t04_naming_docs/TRACE.md) |
