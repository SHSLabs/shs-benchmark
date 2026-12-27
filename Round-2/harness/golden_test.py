#!/usr/bin/env python3
"""Golden-test every round-2 verifier against its golden solution.

Usage: golden_test.py [category_filter]

For each tasks-r2/<cat>/<tid>/ that has a golden/ directory:
  run verify.py with workspace=golden/, agent="golden"
  require points == 20 and passed == True  -> GOLDEN OK
Any verifier that does not score exactly 20/20 on its golden is a TASK BUG
and must be fixed before any agent runs it. Exits non-zero if any fail.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASKS = os.path.join(ROOT, "tasks-r2")
ONLY_CAT = sys.argv[1] if len(sys.argv) > 1 else None

fails, oks = [], []
for cat in sorted(os.listdir(TASKS)):
    if ONLY_CAT and cat != ONLY_CAT:
        continue
    cdir = os.path.join(TASKS, cat)
    if not os.path.isdir(cdir):
        continue
    for tid in sorted(os.listdir(cdir)):
        tdir = os.path.join(cdir, tid)
        golden = os.path.join(tdir, "golden")
        verify = os.path.join(tdir, "verify.py")
        if not (os.path.isdir(golden) and os.path.exists(verify)):
            continue
        r = subprocess.run([sys.executable, verify, golden, "golden"],
                           capture_output=True, text=True, timeout=300, cwd=tdir)
        vout = r.stdout or ""
        try:
            ver = json.loads(vout[vout.index("{"):vout.rindex("}") + 1])
            pts, passed = ver.get("points", 0), ver.get("passed", False)
        except Exception:
            pts, passed = -1, False
            ver = {"error": (r.stderr or vout)[-500:]}
        if pts == 20 and passed:
            oks.append(f"{cat}/{tid}")
            print(f"GOLDEN OK   {cat}/{tid} 20/20", flush=True)
        else:
            fails.append(f"{cat}/{tid}")
            print(f"GOLDEN FAIL {cat}/{tid} points={pts} passed={passed}", flush=True)
            print(json.dumps(ver, indent=2)[:1200], flush=True)

print(f"\n== golden summary: {len(oks)} ok, {len(fails)} FAIL ==")
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
print("ALL GOLDEN VERIFIERS PASS (20/20)")