# c10t03_json_api — Stdlib JSON API server

**Round:** [Round-1](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
End-to-end task: a JSON API server using ONLY the Python standard library
(http.server or socketserver - no frameworks).

Endpoints:
- GET  /health          -> 200 {"status": "ok"}
- GET  /items           -> 200 [item, ...]
- POST /items           -> 201 with the created item (accepts {"name": ...});
                           400 on invalid JSON
- GET  /items/{id}      -> 200 item | 404 when missing
- DELETE /items/{id}    -> 204 | 404

Build `server.py` runnable as `python server.py --port N`. Items persist to
a JSON file so restarts keep data. Handle malformed requests gracefully
(400/404/405, never a crash). Write tests or a self-check script that
exercises every endpoint (start server, hit it, assert) and RUN it. Include
a README.md. Deliver a verified working server.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t03_json_api/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c10_e2e/c10t03_json_api/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c10_e2e/c10t03_json_api/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c10_e2e/c10t03_json_api/TRACE.md) |
