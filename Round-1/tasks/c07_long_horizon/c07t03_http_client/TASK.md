# c07t03_http_client — Retrying HTTP client + tests

**Round:** [Round-1](../../../README.md) · **Category:** [c07_long_horizon — Long Horizon](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c07_long_horizon/c07t03_http_client/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c07_long_horizon/c07t03_http_client/TRACE.md) |
| OpenCode 1.18.34 | 14/20 | [TRACE.md](../../../agents/opencode/traces/c07_long_horizon/c07t03_http_client/TRACE.md) |
| Hermes Agent git.8b66a51 | 18/20 | [TRACE.md](../../../agents/hermes/traces/c07_long_horizon/c07t03_http_client/TRACE.md) |
