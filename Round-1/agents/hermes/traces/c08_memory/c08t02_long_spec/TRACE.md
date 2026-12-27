# c08t02_long_spec — Retain 10-point spec, implement later

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c08_memory](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 120.3s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T16:26:42.436475 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| user management module found | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/hermes/c08_memory/c08t02_long_spec/usermgmt.py | | |
| constraints from turn-1 spec enforced (5 hidden checks) | 16/16 | ✅ |
| ↳ passed | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`prompt2.txt`](prompt2.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c08_memory/c08t02_long_spec/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c08_memory/c08t02_long_spec/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c08_memory/c08t02_long_spec/TRACE.md) — 20/20

Task definition: [c08t02_long_spec/TASK.md](../../../../../tasks/c08_memory/c08t02_long_spec/TASK.md)
