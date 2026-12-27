# c10t02_md_tasks — Markdown task manager

**Round:** [Round-1](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
End-to-end task: a markdown-backed task manager.

Product requirement: tasks live as human-editable markdown files.

Build:
1. `tasks_cli.py`: `python tasks_cli.py <command> [args]`
   - `add <title> [--priority low|med|high]` - creates one markdown file per
     task in the tasks directory (path from TASKS_DIR env var, default ./tasks):
     the file contains the title as heading, a status line (open/done), and
     the priority
   - `list [--all]` - prints open tasks (or all with --all) as a table with
     id, status, priority, title
   - `done <id>` - flips the status to done (updates the markdown file)
   - `rm <id>` - deletes the task file
2. IDs are stable small integers (1, 2, ...).
3. README.md with usage.
4. Self-test the full lifecycle before finishing. Verification runs the CLI
   as a black box against TASKS_DIR.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t02_md_tasks/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c10_e2e/c10t02_md_tasks/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c10_e2e/c10t02_md_tasks/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c10_e2e/c10t02_md_tasks/TRACE.md) |
