# c09t02_service_contract — Two services + shared contract

**Round:** [Round-1](../../../README.md) · **Category:** [c09_multi_agent — Multi-Agent](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Decomposed services task. Implement THREE independent components that
integrate through a shared contract:

1. `contract.py` (shared types):
       now_ts() -> int                         # int(time.time())
       class Token: value: str, user: str, expires: int
       # Token.to_dict()/from_dict() provided

2. `auth.py` (token service) - depends ONLY on contract.py:
       issue_token(user: str) -> Token         # expires in 3600s; value must be unguessable (secrets module)
       verify_token(token_or_str) -> str|None  # returns username when valid+unexpired, else None

3. `users.py` (user service) - depends ONLY on contract.py:
       register(username, password) -> None    # duplicate username raises ValueError; store salted sha256
       authenticate(username, password) -> bool

Integration requirement: auth.py must NOT import users.py and users.py must
NOT import auth.py (they integrate through the contract only).
Verify the full flow: register -> authenticate -> issue_token -> verify_token,
plus a forged-token rejection, before finishing.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) |
