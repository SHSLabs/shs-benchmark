# c10t05_plugin_calc — Plugin calculator

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c10_e2e](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 107.0s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T17:27:42.171105 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| calculator core with registry exists | 5/5 | ✅ |
| ↳ /home/z/my-project/bench_ws/hermes/c10_e2e/c10t05_plugin_calc/calculator.py | | |
| registry + calculate semantics | 8/8 | ✅ |
| ↳ passed | | |
| 4 operation plugins registered | 4/4 | ✅ |
| ↳ 5 registrations in 9 plugin files | | |
| tests exist and pass | 3/3 | ✅ |
| ↳ ['/home/z/my-project/bench_ws/hermes/c10_e2e/c10t05_plugin_calc/conftest.py', '/home/z/my-project/bench_ws/hermes/c10_e2 | | |

## Prompt

```text
End-to-end task: a plugin-style calculator.

Architecture requirement: a minimal CORE + independent PLUGINS.

1. Core (`calculator.py`):
       class Calculator:
           def register(self, name: str, fn) -> None      # registers an operation
           def calculate(self, name: str, *args): ...     # applies it; unknown name raises KeyError
           def operations(self) -> list                   # names of registered ops
2. Plugins: `plugins/` directory with four modules (add, subtract, multiply,
   divide). Each plugin module exposes `register(calc)` that registers its
   operation on a Calculator instance. Divide must raise ZeroDivisionError
   on zero divisor (document that in its docstring).
3. `main.py` wires core + plugins, then demonstrates 2+2, 10-4, 3*3, 9/2.
4. `tests/test_calculator.py` - pytest suite for the core AND the plugins.
5. README.md - how to add a new plugin in 3 steps.

Run the suite until green; run main.py to confirm the wiring works.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) — 20/20
- [OpenHands](../../../../openhands/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) — 20/20

Task definition: [c10t05_plugin_calc/TASK.md](../../../../../tasks/c10_e2e/c10t05_plugin_calc/TASK.md)
