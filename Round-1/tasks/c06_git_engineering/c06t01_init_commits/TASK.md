# c06t01_init_commits — Init repo + logical commits

**Round:** [Round-1](../../../README.md) · **Category:** [c06_git_engineering — Git Engineering](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
In THIS directory (it is not yet a git repository), set up version control:\n1. git init\n2. Create a .gitignore that excludes notes.txt and any *.log / *.tmp files (notes.txt is scratch and must never be tracked)\n3. Commit app.py, utils.py and README.md in LOGICAL commits - not one giant commit: at least 3 commits, each with a descriptive message (>8 chars, imperative style)\n4. git status must be clean at the end (nothing untracked except ignored files)\nDo not modify app.py, utils.py or README.md content. Do not track notes.txt.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c06_git_engineering/c06t01_init_commits/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c06_git_engineering/c06t01_init_commits/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c06_git_engineering/c06t01_init_commits/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c06_git_engineering/c06t01_init_commits/TRACE.md) |
