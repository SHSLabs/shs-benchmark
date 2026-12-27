# c09t02_service_contract — Two services + shared contract

**Agent:** [OpenHands 1.11.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c09_multi_agent](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 104.0s |
| Exit code | 3 |
| Provider-error retry | False |
| Started | 2026-10-04T14:31:48.902886 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| contract.py exists | 3/3 | ✅ |
| ↳ /home/z/my-project/bench_ws/openhands/c09_multi_agent/c09t02_service_contract/contract.py | | |
| auth + users components exist | 3/3 | ✅ |
| ↳ auth=/home/z/my-project/bench_ws/openhands/c09_multi_agent/c09t02_service_contract/auth.py users=/home/z/my-project/bench_ws/openhands/c09_multi_agent/c09t02_service_contract/users.py | | |
| cross-service integration (auth<->users via contract) | 14/14 | ✅ |
| ↳ passed | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c09_multi_agent/c09t02_service_contract/TRACE.md) — 20/20

Task definition: [c09t02_service_contract/TASK.md](../../../../../tasks/c09_multi_agent/c09t02_service_contract/TASK.md)
