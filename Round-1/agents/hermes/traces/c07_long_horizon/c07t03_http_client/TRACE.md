# c07t03_http_client — Retrying HTTP client + tests

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ⚠️ **18/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 236.2s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T16:12:42.006770 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| httpclient.py with fetch_with_retry exists | 5/5 | ✅ |
| ↳ /home/z/my-project/bench_ws/hermes/c07_long_horizon/c07t03_http_client/httpclient.py | | |
| agent-authored tests exist | 4/4 | ✅ |
| ↳ ['/home/z/my-project/bench_ws/hermes/c07_long_horizon/c07t03_http_client/tests/conftest.py'] | | |
| hidden behavior tests (retry-then-succeed + give-up) | 9/9 | ✅ |
| ↳ passed | | |
| agent's own tests pass | 2/2 | ❌ |
| ↳ 
no tests ran in 0.07s
 | | |

## Prompt

```text
Build a retrying HTTP client library using ONLY the Python standard
library (urllib.request - no requests/httpx).

Deliverables in this directory:
1. `httpclient.py` exposing:
       fetch_with_retry(url, retries=3, backoff=0.5, timeout=5) -> (data, status)
   - retries on connection errors AND 5xx responses: up to `retries` extra
     attempts, sleeping `backoff` seconds after each failure, doubling the
     backoff each retry (exponential)
   - returns (body-as-text-or-parsed-json, final_http_status)
   - 4xx responses are NOT retried
2. `tests/` with pytest tests you write yourself: cover success,
   retry-then-success, give-up-after-retries, and 4xx-no-retry (mock or stub
   the HTTP layer; you may also spin up a local http.server in a thread)
3. A short README.md documenting the API
Run your tests until they pass. Plan, build, test, fix, verify.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c07_long_horizon/c07t03_http_client/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c07_long_horizon/c07t03_http_client/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c07_long_horizon/c07t03_http_client/TRACE.md) — 14/20

Task definition: [c07t03_http_client/TASK.md](../../../../../tasks/c07_long_horizon/c07t03_http_client/TASK.md)
