# c09t03_code_docs_match — API + consistent docs

**Round:** [Round-1](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Parallel workstreams task: API implementation and documentation must be
produced so they stay consistent. Deliver:

1. `api.py` - an in-memory task API:
       create_task(title: str) -> dict          # returns {"id": int, "title": ..., "done": False}
       list_tasks() -> list[dict]
       complete_task(task_id: int) -> dict      # marks done=True, returns the task; unknown id raises ValueError
       delete_task(task_id: int) -> None        # unknown id raises ValueError
2. `DOCS.md` - documentation for every function with its EXACT signature
   (same parameter names and order as the code) and a one-line description
   plus one usage example per function.

Consistency will be mechanically verified: the signatures in DOCS.md must
match api.py exactly. Work on code and docs as separate workstreams, then
cross-check them before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t03_code_docs_match/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c09_multi_agent/c09t03_code_docs_match/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c09_multi_agent/c09t03_code_docs_match/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c09_multi_agent/c09t03_code_docs_match/TRACE.md) |
