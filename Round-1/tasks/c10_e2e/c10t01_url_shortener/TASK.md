# c10t01_url_shortener — URL shortener lib

**Round:** [Round-1](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
End-to-end task: build a URL shortener library.

Product requirement: users can shorten long URLs and resolve them back.

Build in this directory:
1. `shortener.py` (or a small package) exposing:
       shorten(url: str, alias: str | None = None) -> str
           # returns the short code; deterministic for the same url
           # (hash-based, e.g. 6+ chars); custom alias honored; alias
           # collision raises ValueError
       resolve(code: str) -> str | None
           # returns the original url, or None when unknown
   Storage: in-memory dict + JSON file persistence (auto-load/save a
   data file next to the module) so codes survive process restarts.
2. `tests/test_shortener.py` - pytest suite covering: round-trip,
   determinism, custom alias, alias collision, unknown code.
3. README.md - usage example in under 20 lines.

Run the suite, make it pass, verify persistence by using the module from a
second python process. Deliver everything working.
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
| SHS-Code v4.4.0 | 4/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t01_url_shortener/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c10_e2e/c10t01_url_shortener/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c10_e2e/c10t01_url_shortener/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c10_e2e/c10t01_url_shortener/TRACE.md) |
