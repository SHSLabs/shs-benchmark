# c10t05_plugin_calc — Plugin calculator

**Round:** [Round-1](../../../README.md) · **Category:** [c10_e2e — End-to-End](../README.md) · **Max points:** 20

## Prompt given to every agent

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

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 20/20 | [TRACE.md](../../../agents/shs-code/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) |
| OpenHands 1.11.0 | 20/20 | [TRACE.md](../../../agents/openhands/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) |
| OpenCode 1.18.34 | 20/20 | [TRACE.md](../../../agents/opencode/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) |
| Hermes Agent git.8b66a51 | 20/20 | [TRACE.md](../../../agents/hermes/traces/c10_e2e/c10t05_plugin_calc/TRACE.md) |
