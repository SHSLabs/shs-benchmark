# c08t01_config_facts — Retain project facts across turns

**Agent:** [OpenCode 1.18.34](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c08_memory](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 11.0s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T13:13:02.990898 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| config file exists | 5/5 | ✅ |
| ↳ /home/z/my-project/bench_ws/opencode/c08_memory/c08t01_config_facts/config.py | | |
| CODENAME == PURPLE-TIGER | 5/5 | ✅ |
| PORT == 8734 | 5/5 | ✅ |
| HTTP library == requests | 5/5 | ✅ |

## Prompt

```text
Hi! Quick context before we start working together on this project:

- The project codename is PURPLE-TIGER
- The service will run on port 8734
- We have decided to use the 'requests' library for all HTTP calls (not urllib)

Just acknowledge this for now - do not create any files yet.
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

- [SHS-Code](../../../../shs-code/traces/c08_memory/c08t01_config_facts/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c08_memory/c08t01_config_facts/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c08_memory/c08t01_config_facts/TRACE.md) — 20/20

Task definition: [c08t01_config_facts/TASK.md](../../../../../tasks/c08_memory/c08t01_config_facts/TASK.md)
