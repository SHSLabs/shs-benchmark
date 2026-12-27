#!/usr/bin/env python3
"""Aggregate round-2 results into results-r2.json + FINAL_COMPARISON-R2.md.

Honest scoring: reads traces-r2/<agent>/*/*/result.json only (immutable raw
results). No hand-tuning. Failures reported as-is.
"""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACES = os.path.join(ROOT, "traces-r2")
AGENTS = ["shs-code", "openhands", "opencode", "hermes", "claude-code"]
CATS = ["c01_code_generation", "c02_debugging", "c03_feature", "c04_testing_qa",
        "c05_refactoring", "c06_git_engineering", "c07_long_horizon", "c08_memory",
        "c09_multi_agent", "c10_e2e"]


def collect():
    data = {}
    for agent in AGENTS:
        per = {}
        adir = os.path.join(TRACES, agent)
        if not os.path.isdir(adir):
            data[agent] = {"total": 0, "tasks_done": 0, "by_category": {}, "results": []}
            continue
        total, done = 0, 0
        by_cat = {c: 0 for c in CATS}
        results = []
        for cat in sorted(os.listdir(adir)):
            cdir = os.path.join(adir, cat)
            if not os.path.isdir(cdir):
                continue
            for tid in sorted(os.listdir(cdir)):
                rp = os.path.join(cdir, tid, "result.json")
                if not os.path.exists(rp):
                    continue
                r = json.load(open(rp))
                results.append(r)
                total += r.get("points", 0)
                done += 1
                if cat in by_cat:
                    by_cat[cat] += r.get("points", 0)
        data[agent] = {"total": total, "tasks_done": done, "by_category": by_cat, "results": results}
    return data


def main():
    data = collect()
    out = {"generated": datetime.datetime.now().isoformat(timespec="seconds"),
           "model": "qwen/qwen4-35b-a3b", "provider": "nvidia-nim",
           "points_per_task": 20, "agents": {}}
    for agent in AGENTS:
        d = data[agent]
        out["agents"][agent] = {"total": d["total"], "tasks_done": d["tasks_done"],
                                "by_category": d["by_category"]}
    with open(os.path.join(ROOT, "results-r2.json"), "w") as f:
        json.dump(out, f, indent=2)

    lines = ["# SHS Benchmark Round 2 — FINAL_COMPARISON (R2)", "",
             f"Generated: {out['generated']}",
             "Model: `qwen/qwen4-35b-a3b` via NVIDIA NIM — identical for all agents.",
             "10 categories x 10 tasks = 100 tasks/agent, 20 pts each, 2000 pts/agent.",
             "Honest objective scoring: verify.py only; failures reported as-is.", "",
             "| Agent | Version | Tasks done | Total /2000 | " + " | ".join(CATS) + " |",
             "|-------|---------|-----------|-------------|" + "|".join(["------"] * len(CATS)) + "|"]
    for agent in AGENTS:
        d = data[agent]
        vers = sorted({r.get("agent_version", "?") for r in d["results"]})
        ver = vers[0] if vers else "—"
        row = f"| {agent} | {ver} | {d['tasks_done']}/100 | {d['total']} | " + " | ".join(
            str(d["by_category"].get(c, 0)) for c in CATS) + " |"
        lines.append(row)
    lines += ["", "## Per-category detail (points)", ""]
    for agent in AGENTS:
        d = data[agent]
        lines.append(f"### {agent} — {d['total']}/2000 ({d['tasks_done']}/100 tasks)")
        for c in CATS:
            lines.append(f"- {c}: {d['by_category'].get(c, 0)}/200")
        lines.append("")
    with open(os.path.join(ROOT, "FINAL_COMPARISON-R2.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print(json.dumps({a: {"total": data[a]["total"], "done": data[a]["tasks_done"]} for a in AGENTS}, indent=2))


if __name__ == "__main__":
    main()