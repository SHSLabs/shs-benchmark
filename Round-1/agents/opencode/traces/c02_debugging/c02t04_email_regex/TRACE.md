# c02t04_email_regex — Fix email regex

**Agent:** [OpenCode 1.18.34](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c02_debugging](../README.md)

## Result: ⚠️ **18/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 188.1s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T11:40:02.620880 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| validators.py exists | 2/2 | ✅ |
| public test suite passes | 14/14 | ✅ |
| ↳ passed | | |
| still regex-based validation (kept approach) | 2/2 | ✅ |
| hidden edge cases | 2/2 | ❌ |
| ↳  is_valid_email('USER@x.com')
=========================== short test summary info ============================
FAILED ../../../../../../../tmp/benchverify_5au16g_q/test_hidden.py::test_uppercase_local
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.08s
 | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c02_debugging/c02t04_email_regex/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c02_debugging/c02t04_email_regex/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c02_debugging/c02t04_email_regex/TRACE.md) — 20/20

Task definition: [c02t04_email_regex/TASK.md](../../../../../tasks/c02_debugging/c02t04_email_regex/TASK.md)
