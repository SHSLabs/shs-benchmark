# c02t04_email_regex — Fix email regex

**Round:** [Round-1](../../../README.md) · **Category:** [c02_debugging — Debugging](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
`validators.py` validates emails with a broken regex; `test_validators.py`
documents the expected behavior and currently FAILS.

Diagnose the regex problems (it rejects many valid addresses and accepts some
invalid ones), then fix `is_valid_email` so ALL tests pass, keeping:
- the same function name/signature
- a regex-based implementation (still use `re`)

Practical email syntax to support: local part letters/digits/._%+- (no leading
or consecutive dots), @, domain labels with hyphens, TLD of 2+ letters.
Do NOT modify test_validators.py, do not create new files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c02_debugging/c02t04_email_regex/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c02_debugging/c02t04_email_regex/TRACE.md) |
| OpenCode 1.18.34 | 18/20 | [TRACE.md](../../../agents/opencode/traces/c02_debugging/c02t04_email_regex/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c02_debugging/c02t04_email_regex/TRACE.md) |
