# c10t03_json_api — Stdlib JSON API server

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c10_e2e](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 282.7s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T17:21:59.028014 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| server module exists | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/hermes/c10_e2e/c10t03_json_api/server.py | | |
| GET /health -> 200 | 3/3 | ✅ |
| GET /items -> 200 JSON list | 3/3 | ✅ |
| POST /items creates + returns id | 4/4 | ✅ |
| GET /items/{id} returns created item | 3/3 | ✅ |
| unknown id -> 404 | 3/3 | ✅ |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c10_e2e/c10t03_json_api/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c10_e2e/c10t03_json_api/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c10_e2e/c10t03_json_api/TRACE.md) — 20/20

Task definition: [c10t03_json_api/TASK.md](../../../../../tasks/c10_e2e/c10t03_json_api/TASK.md)
