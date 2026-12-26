# SHS Benchmark Round 2 — CHECKPOINT (BENCH-CHECKLIST.md)

Mission: JD 2026-12-26 (~/workspace/claude-code-proxy/benchmark-mission.md).
Coordinator: Priya. Delegate (OpenCode + qwen/qwen4-35b-a3b via NVIDIA) does ALL work.

## Fairness contract (identical for all 5 agents)
- Model: `qwen/qwen4-35b-a3b` via NVIDIA NIM (`https://integrate.api.nvidia.com/v1`)
- Key: fetched in-memory from JD's gist; runner exports `NVIDIA_API_KEY` env. NEVER printed/stored in files, logs, traces, or configs.
- 10 categories x 10 fresh current-era tasks = 100 tasks/agent, 20 pts each, 2000 pts/agent, 500 executions total.
- Sequential ONE-BY-ONE runs (NVIDIA RPM ~40; pace + retry/backoff on 429).
- Fresh workspace per run (copy of baseline); finished workspace preserved as trace.
- Identical prompts, baselines, step caps, timeouts, model, key for every agent.
- Objective verify.py only; every verifier golden-tested to exactly 20/20 BEFORE any agent run.
- result.json immutable; never redo a completed scored run.
- No push/release without JD's go-ahead. Commit locally in both repos.

## Agents (record exact versions when installed)
| # | Agent | Version (record) | Adapter path | Status |
|---|-------|------------------|--------------|--------|
| 1 | SHS Code (local repo ~/workspace/repos/SHS-Code) | bump 4.4.0 -> 4.4.1 | harness-r2/agents.py | pending |
| 2 | OpenHands | record | harness-r2/agents.py | pending |
| 3 | OpenCode | v2.6.7 (installed) | harness-r2/agents.py | pending |
| 4 | Hermes | record | harness-r2/agents.py | pending |
| 5 | Claude Code (NEW; routed to same NVIDIA Qwen4 via claude-code-router or equivalent legit translation; same model/prompts/caps/timeouts) | 2.1.355 (installed) | harness-r2/agents.py | pending |

## Phases
### Phase 0 — study round 1 (DONE)
- [x] Read round-1 harness: run_stream.py (sequential, fresh ws, immutable results, provider-error retry), agents.py (4 adapters), vlib.py (verify helpers), oh_run.py (OpenHands SDK runner), task layout tasks/<cat>/<task>/{task.json,verify.py,baseline/}.
- [x] Round-1 results in results.jsonl (shs 968, oh 965, oc 945, hermes 939 / 1000).
- [x] Note: round-1 paths (/home/z/...) are from the old machine; adapt to /home/hatch.

### Phase 1 — environment + agent setup (JD addendum: verify each agent headless on Qwen4 with a SMOKE task before real runs)
- [x] NVIDIA_API_KEY present in runner env (never printed).
- [x] ccr (claude-code-router) installed; profile config studied (sqlite app_config 'default'; providers + profile.claudeCode model map; {env:VAR} credential refs supported in discovery path).
- [ ] SHS-Code: bump version strings to 4.4.1 (pyproject.toml, app/__init__.py, README badges); venv install; config.toml -> qwen/qwen4-35b-a3b on NVIDIA; SMOKE test.
- [ ] OpenHands: pip install current (openhands-sdk / openhands); adapt oh_run.py to NVIDIA; SMOKE test.
- [ ] OpenCode: v2.6.7 present; NVIDIA provider config ({env:NVIDIA_API_KEY}); SMOKE test.
- [ ] Hermes: pip install hermes-agent current (0.19.0); adapt adapter to its CLI; SMOKE test.
- [ ] Claude Code: route -> NVIDIA qwen/qwen4-35b-a3b (apiKey from env, never stored); SMOKE test.
  - DECISION 2026-12-26: ccr (claude-code-router) studied deeply; its Providers[].apiKey is sent verbatim upstream (no {env:} resolution at request time — verified: 401), and the only way to make it work is storing the raw key in its sqlite config, which the mission forbids. Falling back to the mission-sanctioned "equivalent legitimate translation": **litellm proxy** Anthropic /v1/messages -> OpenAI chat/completions on NVIDIA, api_key = os.environ/NVIDIA_API_KEY (in-memory), rpm 38 pacing, drop_params, retries w/ exponential backoff. ccr stopped; config.sqlite backed up to /tmp/opencode/ccr-config-backup-*.sqlite (NVIDIA entry removed again after tests).

### Phase 2 — tasks + verifiers (fresh, current-era, harder; NOT copies of round 1)
- [x] 10 category themes kept: c01_code_generation, c02_debugging, c03_feature, c04_testing_qa, c05_refactoring, c06_git_engineering, c07_long_horizon, c08_memory, c09_multi_agent, c10_e2e.
- [ ] Author 100 tasks in tasks-r2/<cat>/<cat>t<NN>_<slug>/{task.json,verify.py[,baseline/]}.
- [ ] Golden-test EVERY verifier against a golden solution -> exactly 20/20 (golden tests stored in tasks-r2/<task>/golden/ , run via harness-r2/golden_test.py).
- [ ] Commit tasks.

### Phase 3 — runs (sequential, one agent at a time; 100 tasks each)
Order: shs-code, openhands, opencode, hermes, claude-code. Resume-safe: skip tasks with existing result.json.
- [ ] shs-code: 0/100
- [ ] openhands: 0/100
- [ ] opencode: 0/100
- [ ] hermes: 0/100
- [ ] claude-code: 0/100

### Phase 4 — wrap-up
- [ ] Aggregate results-r2 (aggregate.py) -> results-r2.json + FINAL_COMPARISON-R2.md (honest; report failures as-is).
- [ ] SHS-Code README: v4.4.1 + benchmark section + badges; README NOT shortened (keep all existing content).
- [ ] NO changelog in README: create changelog/ folder, move CHANGELOG.md history there, add v4.4.1 entry.
- [ ] Link/embed benchmark artifacts from SHS-Code.
- [ ] BENCH-MISSION-REPORT.md; clean trees; local commits in both repos. NO PUSH without JD.

## Run log (append-only)
- 2026-12-26 17:16 repo state: round-1 complete; round-2 not started. SHS-Code at 4.4.0, tree clean.
- 2026-12-26 17:3x Phase 0 done; tasks-r2/harness-r2/logs-r2 skeletons created; checklist written.