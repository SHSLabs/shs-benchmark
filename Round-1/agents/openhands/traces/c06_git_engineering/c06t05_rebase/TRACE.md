# c06t05_rebase — Rebase + ff-merge linear

**Agent:** [OpenHands 1.11.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c06_git_engineering](../README.md)

## Result: ⚠️ **17/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 96.6s |
| Exit code | 3 |
| Provider-error retry | True |
| Started | 2026-10-04T13:21:48.729094 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| git repo exists | 2/2 | ✅ |
| linear history (no merge commits on main) | 5/5 | ✅ |
| all 5 commits present on main after ff-merge | 4/4 | ✅ |
| ↳ Continue feature
Add feature
Add three
Add two
Add one
 | | |
| main.txt contains one/two/three | 2/2 | ✅ |
| feature.txt contains feature work + continuation | 2/2 | ✅ |
| root commit is 'Add one' (real history) | 2/2 | ✅ |
| clean working tree | 3/3 | ❌ |
| ↳ ?? TASK.md
?? agent_events.jsonl
?? agent_meta.json
?? agent_output.txt
?? placeholder.txt | | |

## Prompt

```text
Do the entire task described in TASK.md in this directory, using real git commands. Work step by step; verify every requirement yourself before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 17/20
- [Hermes Agent](../../../../hermes/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 17/20

Task definition: [c06t05_rebase/TASK.md](../../../../../tasks/c06_git_engineering/c06t05_rebase/TASK.md)
