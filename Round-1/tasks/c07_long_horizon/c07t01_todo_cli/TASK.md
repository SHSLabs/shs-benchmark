# c07t01_todo_cli — TODO CLI app

**Round:** [Round-1](../../../README.md) · **Category:** [c07_long_horizon — Long Horizon](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c07_long_horizon/c07t01_todo_cli/TRACE.md) |
