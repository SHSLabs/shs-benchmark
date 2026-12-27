# c06t05_rebase — Rebase + ff-merge linear

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c06_git_engineering](../README.md)

## Result: ⚠️ **17/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 55.4s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T15:56:45.643063 |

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
- [`workspace_repo.bundle`](workspace_repo.bundle)

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 17/20
- [OpenCode](../../../../opencode/traces/c06_git_engineering/c06t05_rebase/TRACE.md) — 17/20

Task definition: [c06t05_rebase/TASK.md](../../../../../tasks/c06_git_engineering/c06t05_rebase/TASK.md)
