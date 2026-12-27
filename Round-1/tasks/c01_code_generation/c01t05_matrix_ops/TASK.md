# c01t05_matrix_ops — Matrix rotation + spiral

**Round:** [Round-1](../../../README.md) · **Category:** [c01_code_generation — Code Generation](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
Implement matrix operations in `matrix.py` in this directory.

Required API:
    def rotate_90(matrix: list[list[int]]) -> list[list[int]]
        # returns a NEW matrix rotated 90 degrees clockwise; must NOT mutate input
    def spiral_traverse(matrix: list[list[int]]) -> list[int]
        # returns elements in clockwise spiral order, starting top-left

Both functions must handle square and rectangular matrices, plus 1x1.
Include docstrings. Do not create other files.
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
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) |
