# c08t02_long_spec — Retain 10-point spec, implement later

**Round:** [Round-1](../../../README.md) · **Category:** [c08_memory — Memory](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
We are designing a user management module. Here is the FULL specification
we agreed on - remember it, we will implement it later (do NOT write code
yet, just acknowledge):

1. create_user(username, email, password) returns a user dict
2. emails are stored lowercased
3. usernames are unique, case-insensitively (second registration of the same
   name in any casing raises ValueError)
4. usernames are stored lowercased
5. minimum password length is 12 characters (shorter raises ValueError)
6. the returned dict has keys: username, email, password_hash, created_at
7. passwords are never returned in plain text - password_hash contains a
   salted sha256 hexdigest, and repr() of the user never shows the plain
   password
8. duplicate email registrations raise ValueError
9. all errors are ValueError (no bare exceptions)
10. the module is a single file usermgmt.py with no external dependencies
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c08_memory/c08t02_long_spec/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c08_memory/c08t02_long_spec/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c08_memory/c08t02_long_spec/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c08_memory/c08t02_long_spec/TRACE.md) |
