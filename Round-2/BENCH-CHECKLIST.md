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
| 1 | SHS Code (local repo ~/workspace/repos/SHS-Code) | 4.4.1 (bumped, committed) | harness-r2/agents.py | SMOKE PASS |
| 2 | OpenHands | openhands-sdk 1.73.1 | harness-r2/agents.py | pending (fix tool import) |
| 3 | OpenCode | v2.6.7 (installed) | harness-r2/agents.py | pending smoke |
| 4 | Hermes | hermes-agent 0.19.0 | harness-r2/agents.py | pending smoke |
| 5 | Claude Code (NEW; routed to same NVIDIA Qwen4 via litellm translation; same model/prompts/caps/timeouts) | 2.1.355 (installed) | harness-r2/agents.py | SMOKE PASS |

## Phases
### Phase 0 — study round 1 (DONE)
- [x] Read round-1 harness: run_stream.py (sequential, fresh ws, immutable results, provider-error retry), agents.py (4 adapters), vlib.py (verify helpers), oh_run.py (OpenHands SDK runner), task layout tasks/<cat>/<task>/{task.json,verify.py,baseline/}.
- [x] Round-1 results in results.jsonl (shs 968, oh 965, oc 945, hermes 939 / 1000).
- [x] Note: round-1 paths (/home/z/...) are from the old machine; adapt to /home/hatch.

### Phase 1 — environment + agent setup (JD addendum: verify each agent headless on Qwen4 with a SMOKE task before real runs)
- [x] NVIDIA_API_KEY present in runner env (never printed).
- [x] ccr (claude-code-router) installed; profile config studied (sqlite app_config 'default'; providers + profile.claudeCode model map; {env:VAR} credential refs supported in discovery path).
- [x] SHS-Code: version bumped 4.4.0 -> 4.4.1 (committed cd58f68); trust_env proxy fix + config.toml qwen4/NVIDIA (committed d6fa6b8); editable venv install at bench-r2/venvs/shscode. SMOKE PASSED 2026-12-26 15:55 UTC (smoke-shs3: rc=0, smoke.txt=HELLO-SHS, 10-step cap, agent verified its own output; nested workspace/ = SHS internal state store by design).
- [ ] OpenHands: openhands-sdk 1.73.1 installed (bench-r2/venvs/openhands). ISSUE: install-check `openhands.tools` import failed — oh_run.py imports `openhands.sdk.tool.defaults.default_tool_specs`; must verify actual SDK 1.73.1 API surface and adapt before smoke.
- [ ] OpenCode: v2.6.7 present (~/.local/bin/opencode); NVIDIA provider config ({env:NVIDIA_API_KEY}); SMOKE test.
- [ ] Hermes: hermes-agent v0.19.0 installed (bench-r2/venvs/hermes); adapter in harness-r2/agents.py targets its CLI; SMOKE test.
- [x] Claude Code: 2.1.355 (~/.local/bin/claude); routes via litellm proxy 127.0.0.1:4000 (Anthropic /v1/messages -> OpenAI on NVIDIA). SMOKE PASSED 2026-12-26 16:0x UTC (smoke-cc5 via harness adapter: rc=0, 9s, smoke.txt=HELLO-CC-ADAPTER). Two fixes applied: (a) litellm restarted with fresh egress-proxy env — stale token was the root cause of the earlier 600s streaming timeouts; (b) CLAUDE_CONFIG_DIR isolated to bench-r2/claude-home because ~/.claude/settings.json had a stale env.ANTHROPIC_BASE_URL=127.0.0.1:3456 (unrelated leftover) overriding routing + IS_SANDBOX=1 for root --dangerously-skip-permissions.
  - DECISION 2026-12-26: ccr (claude-code-router) studied deeply; its Providers[].apiKey is sent verbatim upstream (no {env:} resolution at request time — verified: 401), and the only way to make it work is storing the raw key in its sqlite config, which the mission forbids. Falling back to the mission-sanctioned "equivalent legitimate translation": **litellm proxy** Anthropic /v1/messages -> OpenAI chat/completions on NVIDIA, api_key = os.environ/NVIDIA_API_KEY (in-memory), rpm 38 pacing, drop_params, retries w/ exponential backoff. ccr stopped; config.sqlite backed up to /tmp/opencode/ccr-config-backup-*.sqlite (NVIDIA entry removed again after tests).
  - litellm proxy installed (bench-r2/venvs/litellm), config bench-r2/litellm-config.yaml (claude-sonnet-4-5/haiku/opus aliases -> qwen4), start script bench-r2/start-litellm.sh (sets safe NO_PROXY; requires NVIDIA_API_KEY in env).

#### Phase 1 findings (2026-12-26, checkpointed for restart-safety)
- NETWORK (critical): direct egress to integrate.api.nvidia.com is BLOCKED (curl --noproxy -> 000, aiohttp direct -> SSL WRONG_VERSION_NUMBER). All traffic MUST go through the env HTTP(S)_PROXY egress proxy (hatch-egress-proxy:3128); with it, curl -> 200 in <1s. NVIDIA_API_KEY is valid via proxy.
- EGRESS PROXY TOKEN ROTATES between sessions: litellm daemon (started earlier) holds a stale proxy credential -> its upstream connections time out at 600s (litellm.log shows Timeout via _create_proxy_connection). FIX: restart litellm (and any long-running daemon) with the CURRENT session env at the start of every work chunk; per-task agent subprocesses inherit fresh env from the runner, so they are fine. Keep-alive: before each batch, verify proxy with a tiny curl; if token changed, restart litellm.
- SHS smoke (15:03) failed: aiohttp connected DIRECT (no proxy env in that run) -> SSL WRONG_VERSION_NUMBER. trust_env=True fix (app/llm/llm.py) is correct and live (editable venv); the smoke run itself lacked the proxy env. Re-run smoke with current env (HTTPS_PROXY present) — expect pass. If trust_env path still misbehaves, fall back to explicit proxy from env per coordinator hint.
- SHS-Code v4.4.1 bump + trust_env fix + config.toml: uncommitted at time of this note -> committing NOW (SHS-Code repo).
- litellm streaming: RESOLVED. Root cause of the earlier 600s timeouts was the stale egress-proxy token in the daemon's env (not litellm config). After restart with fresh env, both non-stream and stream(/v1/chat/completions) return 200 with proper SSE + [DONE]. Claude Code end-to-end smoke passes through litellm. No custom fallback proxy needed.
- Versions recorded: OpenCode v2.6.7, Claude Code 2.1.355, openhands-sdk 1.73.1, Hermes Agent v0.19.0, SHS-Code 4.4.1 (bumped).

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
- 2026-12-26 21:5x (fresh session, UTC 15:4x) Phase 1 findings checkpointed above: network needs env egress proxy (direct blocked), proxy token rotates between sessions (stale-token litellm daemon = 600s timeouts; restart daemon with fresh env each chunk), SHS smoke failed only due to missing proxy env in that run, trust_env fix live via editable venv. Committing SHS-Code v4.4.1 bump + trust_env + config next, then restarting litellm with fresh env and resuming smokes.
- 2026-12-26 22:0x (UTC 16:0x) COMMITTED: shs-benchmark checklist findings (e3ae3ad); SHS-Code bump (cd58f68) + trust_env/config (d6fa6b8). litellm restarted w/ fresh env (PID rotating; verified non-stream+stream 200). SMOKE PASS: SHS-Code (smoke-shs3) + Claude Code (smoke-cc5 via harness adapter, after CLAUDE_CONFIG_DIR isolation + IS_SANDBOX fixes). Remaining smokes: OpenHands (tool import), OpenCode, Hermes. Next: fix openhands tool import, smoke the 3, then Phase 2 task authoring.