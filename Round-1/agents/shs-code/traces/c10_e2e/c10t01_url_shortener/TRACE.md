# c10t01_url_shortener — URL shortener lib

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c10_e2e](../README.md)

## Result: ⚠️ **4/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 196.5s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T16:44:49.811445 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| shortener module exists | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/shs-code/c10_e2e/c10t01_url_shortener/shortener.py | | |
| shorten/resolve semantics (5 hidden tests) | 16/16 | ❌ |
| ↳ pd0v4zn/test_hidden.py:20: in test_alias_collision
    shorten("https://a.com", alias="taken")
shortener.py:85: in shorten
    raise ValueError(
E   ValueError: invalid alias 'taken': must be 6+ chars of A-Z a-z 0-9 - _
=========================== short test summary info ============================
FAILED ../../../../../../../tmp/benchverify_7pd0v4zn/test_hidden.py::test_alias_collision
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 3 passed in 0.09s
 | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c10_e2e/c10t01_url_shortener/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c10_e2e/c10t01_url_shortener/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c10_e2e/c10t01_url_shortener/TRACE.md) — 20/20

Task definition: [c10t01_url_shortener/TASK.md](../../../../../tasks/c10_e2e/c10t01_url_shortener/TASK.md)
