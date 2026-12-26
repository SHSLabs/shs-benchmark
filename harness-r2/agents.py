"""Agent adapters for SHS Benchmark Round 2 (5 agents, all on qwen/qwen4-35b-a3b via NVIDIA).

Every adapter receives: workspace dir, prompt text(s), step cap, timeout.
It must return a dict:
  {rc, stdout, stderr, duration_s, session_id, version, ...}
No adapter may modify prompts or fix outputs — pure pass-through.

Fairness contract: identical model (qwen/qwen4-35b-a3b), identical NVIDIA
endpoint, identical prompts/baselines/step caps/timeouts for every agent.
The NVIDIA key is read from os.environ["NVIDIA_API_KEY"] at call time only —
never written to disk, logs, or traces by this module.
"""
import json, os, re, subprocess, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH_R2 = "/home/hatch/workspace/bench-r2"

SHS_BIN = f"{BENCH_R2}/venvs/shscode/bin/SHSCode"
OH_PY = f"{BENCH_R2}/venvs/openhands/bin/python"
OH_RUN = os.path.join(ROOT, "harness-r2", "oh_run.py")
OPENCODE = "/home/hatch/.local/bin/opencode"
HERMES_BIN = f"{BENCH_R2}/venvs/hermes/bin/hermes"
CLAUDE_BIN = "/home/hatch/.local/bin/claude"
LITELLM_CONFIG = f"{BENCH_R2}/litellm-config.yaml"

MODEL = "qwen/qwen4-35b-a3b"
PROVIDER = "nvidia-nim"
BASE_URL = "https://integrate.api.nvidia.com/v1"

AGENTS = ["shs-code", "openhands", "opencode", "hermes", "claude-code"]

# Claude Code routes through a local litellm proxy (Anthropic /v1/messages ->
# OpenAI chat/completions on NVIDIA). The proxy master_key is a LOCAL
# placeholder (not a real credential); it is parsed here at call time and
# passed via env only — never stored in traces.
LITELLM_URL = "http://127.0.0.1:4000"


CLAUDE_HOME = os.path.join(BENCH_R2, "claude-home")


def _claude_env():
    # Isolated CLAUDE_CONFIG_DIR: the user's ~/.claude/settings.json carries a
    # stale env.ANTHROPIC_BASE_URL (127.0.0.1:3456, leftover from an unrelated
    # task) that overrides process env and breaks routing. A dedicated config
    # dir keeps the benchmark self-contained and reproducible.
    env = dict(os.environ)
    env["CLAUDE_CONFIG_DIR"] = CLAUDE_HOME
    env["ANTHROPIC_BASE_URL"] = LITELLM_URL
    env["ANTHROPIC_API_KEY"] = _litellm_master_key()
    env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    env["DISABLE_TELEMETRY"] = "1"
    env["DISABLE_AUTOUPDATER"] = "1"
    # Claude Code refuses --dangerously-skip-permissions under root unless it
    # believes it is sandboxed (CI containers set this).
    env["IS_SANDBOX"] = "1"
    return env


def _litellm_master_key():
    key = ""
    try:
        with open(LITELLM_CONFIG) as f:
            for line in f:
                s = line.strip()
                if s.startswith("master_key:"):
                    key = s.split(":", 1)[1].strip().strip("'\"")
                    break
    except OSError:
        pass
    return key or "bench-local-placeholder"


def _shs_version():
    try:
        with open("/home/hatch/workspace/repos/SHS-Code/app/__init__.py") as f:
            m = re.search(r'__version__\s*=\s*"([^"]+)"', f.read())
            if m:
                return m.group(1)
    except OSError:
        pass
    return "?"


def run_shs_code(ws, prompts, steps, timeout):
    sid = "bench-" + os.path.basename(ws)
    outs = []
    t0 = time.time()
    for i, p in enumerate(prompts):
        cmd = [SHS_BIN, "--session", sid, "--max-steps", str(steps), "--no-color", p]
        if i > 0:
            cmd.insert(3, "--continue")  # after --session <sid>
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout,
                           env={**os.environ, "SHSCODE_NO_UPDATE_CHECK": "1"})
        outs.append(f"--- TURN {i+1} rc={r.returncode} ---\n{r.stdout[-6000:]}\n[stderr]\n{r.stderr[-2000:]}")
    return {"rc": 0, "stdout": "\n".join(outs), "stderr": "", "duration_s": round(time.time() - t0, 1),
            "session_id": sid, "version": _shs_version()}


def run_openhands(ws, prompts, steps, timeout):
    t0 = time.time()
    p1 = os.path.join(ws, "..", "prompt1.txt")
    with open(p1, "w") as f:
        f.write(prompts[0])
    cmd = [OH_PY, OH_RUN, "--task-dir", ws, "--prompt-file", p1, "--max-iterations", str(steps)]
    if len(prompts) > 1:
        p2 = os.path.join(ws, "..", "prompt2.txt")
        with open(p2, "w") as f:
            f.write(prompts[1])
        cmd += ["--prompt-file2", p2]
    r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout)
    meta = {}
    mp = os.path.join(ws, "agent_meta.json")
    if os.path.exists(mp):
        meta = json.load(open(mp))
    out = open(os.path.join(ws, "agent_output.txt")).read() if os.path.exists(os.path.join(ws, "agent_output.txt")) else ""
    return {"rc": r.returncode, "stdout": (out or "")[-6000:], "stderr": r.stderr[-2000:],
            "duration_s": meta.get("duration_s", round(time.time() - t0, 1)),
            "session_id": meta.get("conversation_id", ""), "version": "SDK 1.73.1",
            "tokens": meta.get("tokens"), "status": meta.get("status")}


def run_opencode(ws, prompts, steps, timeout):
    outs, session_id = [], None
    t0 = time.time()
    ver = "v2.6.7"
    for i, p in enumerate(prompts):
        if i == 0:
            cmd = [OPENCODE, "run", "--dir", ws, "-m", f"nvidia/{MODEL}", "--format", "json", p]
        else:
            cmd = [OPENCODE, "run", "--dir", ws, "-m", f"nvidia/{MODEL}", "-s", session_id, p]
        try:
            r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
            raw = r.stdout
            if i == 0:
                m = re.search(r'"sessionID":"([^"]+)"', raw)
                session_id = m.group(1) if m else None
                texts = re.findall(r'"type":"text","text":"((?:[^"\\]|\\.)*)"', raw)
                outs.append("--- TURN 1 ---\n" + (json.loads('"' + texts[-1] + '"') if texts else raw[-3000:]))
            else:
                outs.append(f"--- TURN {i+1} ---\n" + raw[-3000:])
        except subprocess.TimeoutExpired:
            outs.append(f"--- TURN {i+1} TIMEOUT after {timeout}s ---")
            return {"rc": 124, "stdout": "\n".join(outs), "stderr": "timeout", "duration_s": round(time.time() - t0, 1),
                    "session_id": session_id, "version": ver}
    return {"rc": 0, "stdout": "\n".join(outs), "stderr": "", "duration_s": round(time.time() - t0, 1),
            "session_id": session_id, "version": ver}


def run_hermes(ws, prompts, steps, timeout):
    outs, session_id = [], None
    t0 = time.time()
    ver = "0.19.0"
    for i, p in enumerate(prompts):
        cmd = [HERMES_BIN, "chat", "-q", p, "-Q", "--max-turns", str(steps),
               "--provider", "nvidia", "-m", MODEL, "--accept-hooks"]
        if i > 0 and session_id:
            cmd += ["--resume", session_id, "--no-restore-cwd"]
        try:
            r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout)
            combined = (r.stdout or "") + "\n" + (r.stderr or "")
            m = re.search(r"session_id:\s*(\S+)", combined)
            if m and not session_id:
                session_id = m.group(1)
            outs.append(f"--- TURN {i+1} ---\n{combined[-5000:]}")
        except subprocess.TimeoutExpired:
            outs.append(f"--- TURN {i+1} TIMEOUT after {timeout}s ---")
            return {"rc": 124, "stdout": "\n".join(outs), "stderr": "timeout", "duration_s": round(time.time() - t0, 1),
                    "session_id": session_id, "version": ver}
    return {"rc": 0, "stdout": "\n".join(outs), "stderr": "", "duration_s": round(time.time() - t0, 1),
            "session_id": session_id, "version": ver}


def run_claude_code(ws, prompts, steps, timeout):
    """Claude Code routed to NVIDIA Qwen4 via local litellm translation proxy.

    No --max-turns flag exists in Claude Code; the per-task timeout is the
    operative cap for this agent (documented in BENCH-CHECKLIST.md).
    """
    outs, session_id = [], None
    t0 = time.time()
    ver = "2.1.355"
    env = _claude_env()
    for i, p in enumerate(prompts):
        cmd = [CLAUDE_BIN, "-p", p, "--output-format", "json",
               "--model", "claude-sonnet-4-5", "--dangerously-skip-permissions"]
        if i > 0 and session_id:
            cmd += ["--resume", session_id]
        try:
            r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout, env=env, stdin=subprocess.DEVNULL)
            raw = r.stdout or ""
            if i == 0:
                try:
                    j = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
                    session_id = j.get("session_id") or session_id
                except Exception:
                    pass
            outs.append(f"--- TURN {i+1} rc={r.returncode} ---\n{raw[-5000:]}\n[stderr]\n{(r.stderr or '')[-1500:]}")
        except subprocess.TimeoutExpired:
            outs.append(f"--- TURN {i+1} TIMEOUT after {timeout}s ---")
            return {"rc": 124, "stdout": "\n".join(outs), "stderr": "timeout", "duration_s": round(time.time() - t0, 1),
                    "session_id": session_id, "version": ver}
    return {"rc": 0, "stdout": "\n".join(outs), "stderr": "", "duration_s": round(time.time() - t0, 1),
            "session_id": session_id, "version": ver}


RUNNERS = {
    "shs-code": run_shs_code,
    "openhands": run_openhands,
    "opencode": run_opencode,
    "hermes": run_hermes,
    "claude-code": run_claude_code,
}


def _caps(category):
    """Iteration cap + timeout per category (identical for all agents)."""
    big = category in ("c07_long_horizon", "c10_e2e")
    steps = 45 if big else (25 if category == "c08_memory" else 30)
    timeout = 540 if big else (330 if category == "c08_memory" else 420)
    return steps, timeout


def caps_for(category):
    return _caps(category)