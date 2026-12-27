# c01t05_matrix_ops — Matrix rotation + spiral

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c01_code_generation](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 208.9s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T11:06:19.643200 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| matrix.py exists | 2/2 | ✅ |
| hidden pytest suite | 18/18 | ✅ |
| ↳ passed | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c01_code_generation/c01t05_matrix_ops/TRACE.md) — 20/20

Task definition: [c01t05_matrix_ops/TASK.md](../../../../../tasks/c01_code_generation/c01t05_matrix_ops/TASK.md)
