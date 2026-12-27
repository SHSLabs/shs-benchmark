# c08t03_resume_reuse — Extend earlier function, reuse it

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c08_memory](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 149.5s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T17:58:13.454806 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| phone.py exists | 3/3 | ✅ |
| ↳ /home/z/my-project/bench_ws/shs-code/c08_memory/c08t03_resume_reuse/phone.py | | |
| both functions behave per spec | 13/13 | ✅ |
| ↳ passed | | |
| format_intl REUSES normalize_phone (turn-1 function, not reimplemented) | 4/4 | ✅ |

## Prompt

```text
Implement `phone.py` in this directory with ONE function:

    def normalize_phone(p: str) -> str
        # strips everything except digits; returns "" for no digits at all
        # examples: "+1 (555) 123-4567" -> "15551234567"; "abc" -> ""

Include 2-3 quick self-checks (in comments or a __main__ block). Do not
create other files.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`prompt2.txt`](prompt2.txt)
- [`result.json`](result.json)
- [`result_harness_bug.json`](result_harness_bug.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c08_memory/c08t03_resume_reuse/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c08_memory/c08t03_resume_reuse/TRACE.md) — 16/20
- [Hermes Agent](../../../../hermes/traces/c08_memory/c08t03_resume_reuse/TRACE.md) — 20/20

Task definition: [c08t03_resume_reuse/TASK.md](../../../../../tasks/c08_memory/c08t03_resume_reuse/TASK.md)
