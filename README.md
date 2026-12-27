# 🏆 SHS Benchmark

Structured, reproducible benchmarks of AI coding agents on identical tasks,
identical model, identical limits — scored objectively, with full per-task
and per-trace evidence you can click through.

<p align="center">
  <img src="https://img.shields.io/badge/Round_2_winner-SHS--Code_1977%2F2000-gold?style=for-the-badge" alt="Round 2 winner" />
  <img src="https://img.shields.io/badge/Round_1_winner-SHS--Code_968%2F1000-gold?style=for-the-badge" alt="Round 1 winner" />
</p>

---

## 📁 Structure

```
shs-benchmark/
├── README.md          ← you are here (both rounds at a glance)
├── Round-1/           ← 4 agents × 50 tasks, Agnes model
│   ├── README.md      ← round overview, ranking, category table
│   ├── FINAL_COMPARISON.md
│   ├── tasks/         ← per category → per task (TASK.md, verify.py, baseline)
│   ├── agents/        ← per tool → README + traces per category/task (TRACE.md)
│   └── harness/       ← adapters + runner
└── Round-2/           ← SHS-Code vs Claude Code, 100 tasks, Qwen4/NVIDIA
    ├── README.md
    ├── FINAL_COMPARISON.md
    ├── tasks/
    ├── agents/        ← shs-code/ · claude-code/
    └── harness/
```

Every folder has a README that explains what is inside and links onward:
round → agent → category → task → trace. Every task has a `TASK.md`
(prompt + scoring + results) and every run has a `TRACE.md`
(score, check-by-check breakdown, prompt, evidence files, links to the
same task by the other agents).

---

## 🥊 Round 2 — SHS-Code vs Claude Code (2026-12-26/27)

100 fresh tasks (10 categories × 10), both agents on the identical model
`qwen/qwen4-35b-a3b` via NVIDIA NIM. **[Full round →](Round-2/README.md)**
· [final comparison](Round-2/FINAL_COMPARISON.md)

| Rank | Agent | Score |
|---|---|---:|
| 🥇 | [SHS-Code v4.4.1](Round-2/agents/shs-code/README.md) | **1977/2000** |
| 🥈 | [Claude Code 2.1.355](Round-2/agents/claude-code/README.md) | 1939/2000 |

**SHS-Code wins by 38 points.** The gap came from
Testing/QA (SHS-Code 200/200 vs Claude Code 144/200); Claude Code took
Git Engineering (200/200 vs 182/200); every other category tied.

---

## 🥊 Round 1 — 4 agents (2026-10-04)

50 tasks (10 categories × 5), all agents on Agnes AI `agnes-3.0-flash`.
**[Full round →](Round-1/README.md)**
· [final comparison](Round-1/FINAL_COMPARISON.md)

| Rank | Agent | Score |
|---|---|---:|
| 🥇 | [SHS-Code v4.4.0](Round-1/agents/shs-code/README.md) | **968/1000** |
| 🥈 | [OpenHands 1.11.0](Round-1/agents/openhands/README.md) | 965/1000 |
| 🥉 | [OpenCode 1.18.34](Round-1/agents/opencode/README.md) | 945/1000 |
| 4 | [Hermes Agent](Round-1/agents/hermes/README.md) | 939/1000 |

---

## ⚖️ How scoring works (both rounds)

- **20 points per task**, objective checks only — hidden tests, behavioural
  contracts, structural requirements, git state. No human or LLM judging.
- Every verifier was **golden-tested**: the reference solution scores
  exactly 20/20, and wrong solutions fail.
- **Identical conditions**: same prompt, same baseline files, same step
  caps and timeouts, same model and API key, fresh isolated workspace
  per run, agents run one at a time.
- **Full evidence**: each trace folder keeps the prompt, run log, the
  agent's actual output files, `verification.json` (check by check) and
  `result.json` (score) — start from any agent README and click down.
- Flaws found mid-run are disclosed in the round's FINAL_COMPARISON,
  never hidden.

Rounds use different tasks and models, so scores are comparable
**within** a round, not across rounds.
