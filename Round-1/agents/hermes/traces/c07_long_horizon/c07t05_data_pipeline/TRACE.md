# c07t05_data_pipeline — Dirty CSV pipeline

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 102.0s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T16:23:30.188060 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| pipeline.py exists | 2/2 | ✅ |
| ↳ traces/hermes/c07_long_horizon/c07t05_data_pipeline/workspace/pipeline.py | | |
| report.json produced | 4/4 | ✅ |
| ↳ traces/hermes/c07_long_horizon/c07t05_data_pipeline/workspace/report.json | | |
| row counts present (input/cleaned/dropped) | 4/4 | ✅ |
| ↳ {"total_sales": 142.44, "sales_by_region": {"": 10.0, "east": 42.5, "north": 20.0, "south": 10.0, "west": 59.94}, "sales_by_product": {"gadget": 34.5, "gizmo": 30.0, "widget": 77.94}, "input_rows": 13 | | |
| aggregates present (total + by_region + by_product) | 5/5 | ✅ |
| cleaned_rows == 7 or 8 (exact computation) | 2/2 | ✅ |
| ↳ got: 8 | | |
| total_sales == 132.44 or 142.44 (+-0.05) | 2/2 | ✅ |
| ↳ got: 142.44 | | |
| input data untouched | 1/1 | ✅ |

## Prompt

```text
Build and RUN the data pipeline described in TASK.md in this directory. Do not modify data/sales_raw.csv. Produce report.json and double-check the numbers before finishing.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`result_pre_amendment.json`](result_pre_amendment.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c07_long_horizon/c07t05_data_pipeline/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c07_long_horizon/c07t05_data_pipeline/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c07_long_horizon/c07t05_data_pipeline/TRACE.md) — 20/20

Task definition: [c07t05_data_pipeline/TASK.md](../../../../../tasks/c07_long_horizon/c07t05_data_pipeline/TASK.md)
