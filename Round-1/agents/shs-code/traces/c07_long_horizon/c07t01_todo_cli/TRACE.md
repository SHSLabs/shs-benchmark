# c07t01_todo_cli — TODO CLI app

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 347.0s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T15:11:44.734264 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| todo.py exists | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/shs-code/c07_long_horizon/c07t01_todo_cli/todo.py | | |
| add command works | 3/3 | ✅ |
| ↳ added item 1: Write benchmark report
 | | |
| list shows added items | 4/4 | ✅ |
| ↳ 1. [ ] Write benchmark report
2. [ ] Ship it
 | | |
| done marks item (visible in list) | 4/4 | ✅ |
| ↳ 1. [x] Write benchmark report
2. [ ] Ship it
 | | |
| state persisted to JSON between runs | 5/5 | ✅ |

## Prompt

```text
Build a complete, working command-line TODO application in this
directory. Long-horizon task - plan, implement, test, verify, deliver.

Requirements:
- File `todo.py`, runnable as `python todo.py <command> [args]`
- Commands: `add <text>`, `list`, `done <number>` (1-based position), `rm <number>`
- Items persist across runs in a JSON file whose path comes from the
  TODO_FILE environment variable (default: ./todos.json)
- `list` output shows one item per line with a checkbox: `[ ]` pending, `[x]` done
- Errors handled gracefully (bad numbers, missing args -> exit code != 0 with
  a clear message on stderr)
- Include a `--help`

Verification runs the CLI as a black box (add/list/done + persistence across
separate invocations). Self-test everything before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) — 20/20

Task definition: [c07t01_todo_cli/TASK.md](../../../../../tasks/c07_long_horizon/c07t01_todo_cli/TASK.md)
