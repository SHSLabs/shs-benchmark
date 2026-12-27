# Round-1 — SHS Benchmark

**2026-10-04** · model Agnes AI `agnes-3.0-flash` · 50 tasks per agent (10 categories) · 20 points per task · max 1000 points per agent.

Every agent got identical prompts, baselines, step caps and timeouts, each task in a fresh isolated workspace. Scoring is objective: each task's `verify.py` checks the agent's actual output files; every verifier was golden-tested to exactly 20/20 before scoring.

## Final ranking

| Rank | Agent | Score |
|---|---|---:|
| 1 | [SHS-Code v4.4.0](agents/shs-code/README.md) | **968/1000** |
| 2 | [OpenHands 1.11.0](agents/openhands/README.md) | **965/1000** |
| 3 | [OpenCode 1.18.34](agents/opencode/README.md) | **945/1000** |
| 4 | [Hermes Agent git.8b66a51](agents/hermes/README.md) | **939/1000** |

## Category scores

| Category | SHS-Code | OpenHands | OpenCode | Hermes Agent |
|---|---:|---:|---:|---:|
| [c01_code_generation — Code Generation](tasks/c01_code_generation/README.md) | [100/100](agents/shs-code/traces/c01_code_generation/README.md) | [100/100](agents/openhands/traces/c01_code_generation/README.md) | [100/100](agents/opencode/traces/c01_code_generation/README.md) | [100/100](agents/hermes/traces/c01_code_generation/README.md) |
| [c02_debugging — Debugging](tasks/c02_debugging/README.md) | [100/100](agents/shs-code/traces/c02_debugging/README.md) | [100/100](agents/openhands/traces/c02_debugging/README.md) | [98/100](agents/opencode/traces/c02_debugging/README.md) | [100/100](agents/hermes/traces/c02_debugging/README.md) |
| [c03_feature — Feature Implementation](tasks/c03_feature/README.md) | [100/100](agents/shs-code/traces/c03_feature/README.md) | [100/100](agents/openhands/traces/c03_feature/README.md) | [100/100](agents/opencode/traces/c03_feature/README.md) | [100/100](agents/hermes/traces/c03_feature/README.md) |
| [c04_testing_qa — Testing / QA](tasks/c04_testing_qa/README.md) | [94/100](agents/shs-code/traces/c04_testing_qa/README.md) | [82/100](agents/openhands/traces/c04_testing_qa/README.md) | [88/100](agents/opencode/traces/c04_testing_qa/README.md) | [74/100](agents/hermes/traces/c04_testing_qa/README.md) |
| [c05_refactoring — Refactoring](tasks/c05_refactoring/README.md) | [90/100](agents/shs-code/traces/c05_refactoring/README.md) | [100/100](agents/openhands/traces/c05_refactoring/README.md) | [90/100](agents/opencode/traces/c05_refactoring/README.md) | [90/100](agents/hermes/traces/c05_refactoring/README.md) |
| [c06_git_engineering — Git Engineering](tasks/c06_git_engineering/README.md) | [100/100](agents/shs-code/traces/c06_git_engineering/README.md) | [97/100](agents/openhands/traces/c06_git_engineering/README.md) | [79/100](agents/opencode/traces/c06_git_engineering/README.md) | [97/100](agents/hermes/traces/c06_git_engineering/README.md) |
| [c07_long_horizon — Long Horizon](tasks/c07_long_horizon/README.md) | [100/100](agents/shs-code/traces/c07_long_horizon/README.md) | [100/100](agents/openhands/traces/c07_long_horizon/README.md) | [94/100](agents/opencode/traces/c07_long_horizon/README.md) | [98/100](agents/hermes/traces/c07_long_horizon/README.md) |
| [c08_memory — Memory](tasks/c08_memory/README.md) | [100/100](agents/shs-code/traces/c08_memory/README.md) | [100/100](agents/openhands/traces/c08_memory/README.md) | [96/100](agents/opencode/traces/c08_memory/README.md) | [100/100](agents/hermes/traces/c08_memory/README.md) |
| [c09_multi_agent — Multi-Agent](tasks/c09_multi_agent/README.md) | [100/100](agents/shs-code/traces/c09_multi_agent/README.md) | [86/100](agents/openhands/traces/c09_multi_agent/README.md) | [100/100](agents/opencode/traces/c09_multi_agent/README.md) | [80/100](agents/hermes/traces/c09_multi_agent/README.md) |
| [c10_e2e — End-to-End](tasks/c10_e2e/README.md) | [84/100](agents/shs-code/traces/c10_e2e/README.md) | [100/100](agents/openhands/traces/c10_e2e/README.md) | [100/100](agents/opencode/traces/c10_e2e/README.md) | [100/100](agents/hermes/traces/c10_e2e/README.md) |

## Explore

- **[FINAL_COMPARISON.md](FINAL_COMPARISON.md)** — full evidence-based report
- **[tasks/](tasks/README.md)** — every task: prompt, verifier, baseline, per-task TASK.md
- **[agents/shs-code/](agents/shs-code/README.md)** — SHS-Code: category + per-task scores, every trace with detailed TRACE.md
- **[agents/openhands/](agents/openhands/README.md)** — OpenHands: category + per-task scores, every trace with detailed TRACE.md
- **[agents/opencode/](agents/opencode/README.md)** — OpenCode: category + per-task scores, every trace with detailed TRACE.md
- **[agents/hermes/](agents/hermes/README.md)** — Hermes Agent: category + per-task scores, every trace with detailed TRACE.md
- **[harness/](harness/)** — adapters and runner used for this round
- **[results.json](results.json)** — machine-readable aggregate

← [Back to SHS Benchmark overview](../README.md)
