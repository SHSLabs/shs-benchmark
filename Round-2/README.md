# Round-2 — SHS Benchmark

**2026-12-26/27** · model `qwen/qwen4-35b-a3b` via NVIDIA NIM (~40 RPM) · 100 tasks per agent (10 categories) · 20 points per task · max 2000 points per agent.

Every agent got identical prompts, baselines, step caps and timeouts, each task in a fresh isolated workspace. Scoring is objective: each task's `verify.py` checks the agent's actual output files; every verifier was golden-tested to exactly 20/20 before scoring.

## Final ranking

| Rank | Agent | Score |
|---|---|---:|
| 1 | [SHS-Code v4.4.1](agents/shs-code/README.md) | **1977/2000** |
| 2 | [Claude Code 2.1.355](agents/claude-code/README.md) | **1939/2000** |

## Category scores

| Category | SHS-Code | Claude Code |
|---|---:|---:|
| [c01_code_generation — Code Generation](tasks/c01_code_generation/README.md) | [200/200](agents/shs-code/traces/c01_code_generation/README.md) | [200/200](agents/claude-code/traces/c01_code_generation/README.md) |
| [c02_debugging — Debugging](tasks/c02_debugging/README.md) | [195/200](agents/shs-code/traces/c02_debugging/README.md) | [195/200](agents/claude-code/traces/c02_debugging/README.md) |
| [c03_feature — Feature Implementation](tasks/c03_feature/README.md) | [200/200](agents/shs-code/traces/c03_feature/README.md) | [200/200](agents/claude-code/traces/c03_feature/README.md) |
| [c04_testing_qa — Testing / QA](tasks/c04_testing_qa/README.md) | [200/200](agents/shs-code/traces/c04_testing_qa/README.md) | [144/200](agents/claude-code/traces/c04_testing_qa/README.md) |
| [c05_refactoring — Refactoring](tasks/c05_refactoring/README.md) | [200/200](agents/shs-code/traces/c05_refactoring/README.md) | [200/200](agents/claude-code/traces/c05_refactoring/README.md) |
| [c06_git_engineering — Git Engineering](tasks/c06_git_engineering/README.md) | [182/200](agents/shs-code/traces/c06_git_engineering/README.md) | [200/200](agents/claude-code/traces/c06_git_engineering/README.md) |
| [c07_long_horizon — Long Horizon](tasks/c07_long_horizon/README.md) | [200/200](agents/shs-code/traces/c07_long_horizon/README.md) | [200/200](agents/claude-code/traces/c07_long_horizon/README.md) |
| [c08_memory — Memory](tasks/c08_memory/README.md) | [200/200](agents/shs-code/traces/c08_memory/README.md) | [200/200](agents/claude-code/traces/c08_memory/README.md) |
| [c09_multi_agent — Multi-Agent](tasks/c09_multi_agent/README.md) | [200/200](agents/shs-code/traces/c09_multi_agent/README.md) | [200/200](agents/claude-code/traces/c09_multi_agent/README.md) |
| [c10_e2e — End-to-End](tasks/c10_e2e/README.md) | [200/200](agents/shs-code/traces/c10_e2e/README.md) | [200/200](agents/claude-code/traces/c10_e2e/README.md) |

## Explore

- **[FINAL_COMPARISON.md](FINAL_COMPARISON.md)** — full evidence-based report
- **[tasks/](tasks/README.md)** — every task: prompt, verifier, baseline, per-task TASK.md
- **[agents/shs-code/](agents/shs-code/README.md)** — SHS-Code: category + per-task scores, every trace with detailed TRACE.md
- **[agents/claude-code/](agents/claude-code/README.md)** — Claude Code: category + per-task scores, every trace with detailed TRACE.md
- **[harness/](harness/)** — adapters and runner used for this round
- **[results.json](results.json)** — machine-readable aggregate

← [Back to SHS Benchmark overview](../README.md)
